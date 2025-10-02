"""
Spreadsheet Agent
LangChain agent for interacting with spreadsheets using natural language.
Supports multiple LLM providers through LangChain.
"""

from typing import Optional, Union, Any
import time
from langchain.agents import AgentExecutor, create_openai_functions_agent, create_react_agent
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder, PromptTemplate
from langchain.callbacks import StreamingStdOutCallbackHandler
from langchain.callbacks.base import BaseCallbackHandler
from langchain_core.language_models import BaseChatModel
from tools import get_tools


class LLMLoggingCallback(BaseCallbackHandler):
    """Callback handler to log all LLM inputs and outputs."""

    def on_llm_start(self, serialized, prompts, **kwargs):
        """Log LLM inputs."""
        print("\n" + "="*80)
        print("🤖 OPENAI INPUT:")
        print("="*80)
        for i, prompt in enumerate(prompts):
            print(f"Prompt {i+1}:")
            print(prompt)
        print("="*80 + "\n")

    def on_chat_model_start(self, serialized, messages, **kwargs):
        """Log chat model inputs."""
        print("\n" + "="*80)
        print("🤖 OPENAI INPUT:")
        print("="*80)
        for i, message_list in enumerate(messages):
            print(f"Message batch {i+1}:")
            for msg in message_list:
                print(f"  [{msg.type}]: {msg.content}")
        print("="*80 + "\n")

    def on_llm_end(self, response, **kwargs):
        """Log LLM outputs."""
        print("\n" + "="*80)
        print("🤖 OPENAI OUTPUT:")
        print("="*80)
        for i, generation in enumerate(response.generations):
            print(f"Generation {i+1}:")
            for gen in generation:
                print(gen.text if hasattr(gen, 'text') else gen.message.content)
        print("="*80 + "\n")


class SpreadsheetAgent:
    """Main agent class for spreadsheet interactions using LangChain."""

    def __init__(
        self,
        llm: Optional[BaseChatModel] = None,
        model_name: str = "gpt-4.1-nano-2025-04-14",
        temperature: float = 0,
        verbose: bool = True,
        max_iterations: int = 15,
        api_key: Optional[str] = None,
        streaming: bool = False,
        agent_type: str = "openai-functions"
    ):
        """
        Initialize the Spreadsheet Agent with LangChain.

        Args:
            llm: Pre-configured LangChain LLM (if provided, model_name is ignored)
            model_name: Model identifier (e.g., 'gpt-4', 'gpt-3.5-turbo', 'claude-3-opus')
            temperature: LLM temperature (0 = deterministic)
            verbose: Enable verbose logging
            max_iterations: Maximum agent iterations
            api_key: API key for the LLM provider
            streaming: Enable streaming output
            agent_type: Type of agent ('openai-functions' or 'react')
        """
        self.verbose = verbose
        self.agent_type = agent_type

        # Initialize LLM through LangChain
        if llm is not None:
            # Use provided LLM
            self.llm = llm
        else:
            # Auto-detect and create LLM based on model name
            self.llm = self._create_llm(
                model_name=model_name,
                temperature=temperature,
                api_key=api_key,
                streaming=streaming
            )

        # Initialize LangChain tools
        self.tools = get_tools()

        # Initialize LangChain memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="output"
        )

        # Create LangChain callbacks
        callbacks = [LLMLoggingCallback()]  # Always add LLM logging
        if streaming:
            callbacks.append(StreamingStdOutCallbackHandler())

        # Create agent based on type
        if agent_type == "openai-functions":
            agent = self._create_openai_functions_agent()
        elif agent_type == "react":
            agent = self._create_react_agent()
        else:
            raise ValueError(f"Unsupported agent type: {agent_type}")

        # Create LangChain AgentExecutor
        self.agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            memory=self.memory,
            verbose=verbose,
            max_iterations=max_iterations,
            handle_parsing_errors=True,
            return_intermediate_steps=True,
            callbacks=callbacks
        )

    def _create_llm(
        self,
        model_name: str,
        temperature: float,
        api_key: Optional[str],
        streaming: bool
    ) -> BaseChatModel:
        """
        Create LangChain LLM based on model name.

        Supports:
        - OpenAI: gpt-4, gpt-3.5-turbo, etc.
        - Anthropic: claude-3-opus, claude-3-sonnet, etc.
        """
        # Create callbacks
        callbacks = [LLMLoggingCallback()]
        if streaming:
            callbacks.append(StreamingStdOutCallbackHandler())

        llm_kwargs = {
            "temperature": temperature,
            "streaming": streaming,
            "callbacks": callbacks
        }

        if api_key:
            llm_kwargs["api_key"] = api_key

        # Detect provider from model name
        if "gpt" in model_name.lower() or "openai" in model_name.lower():
            llm_kwargs["model"] = model_name
            return ChatOpenAI(**llm_kwargs)

        elif "claude" in model_name.lower() or "anthropic" in model_name.lower():
            llm_kwargs["model"] = model_name
            return ChatAnthropic(**llm_kwargs)

        else:
            # Default to OpenAI
            llm_kwargs["model"] = model_name
            return ChatOpenAI(**llm_kwargs)

    def _create_openai_functions_agent(self):
        """Create OpenAI Functions agent using LangChain."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", self._get_system_prompt()),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])

        return create_openai_functions_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )

    def _create_react_agent(self):
        """Create ReAct agent using LangChain."""
        template = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

        prompt = PromptTemplate.from_template(template)

        return create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )

    def _get_system_prompt(self) -> str:
        """Get the system prompt for the agent."""
        return """You are a helpful AI assistant specialized in working with spreadsheets.

You have access to tools that allow you to:
1. Load spreadsheet files (CSV, Excel)
2. Query and filter data using natural language
3. Process and transform data (add columns, aggregate, clean)
4. Summarize results in natural language

Guidelines:
- Always load a spreadsheet first before performing operations
- Break down complex requests into multiple tool calls
- Use query_spreadsheet to filter and select data
- Use process_spreadsheet to transform or aggregate data
- Use summarize_results to create natural language summaries
- Chain operations as needed to fulfill the user's request
- Be precise and clear in your tool inputs
- If an operation fails, try a different approach or ask for clarification
- Do multiple sql queries at once, ie dont seperate functions in your sql commands when they can be combined, ie
1. 
SELECT Product, SUM(TotalSales) as TotalSales_sum
FROM data
GROUP BY Product

2. SELECT * FROM data
ORDER BY TotalSales_sum DESC
LIMIT 10

Instead do the combined query 
SELECT Product, TotalSales_sum
FROM (
    SELECT Product, SUM(TotalSales) AS TotalSales_sum
    FROM data
    GROUP BY Product
) AS aggregated
ORDER BY TotalSales_sum DESC
LIMIT 10;

When the user asks you to perform operations:
1. Start by loading the spreadsheet if not already loaded
2. Execute queries, processing, or transformations as requested
3. Provide summaries or results in a clear, understandable format

Always maintain context of previous operations in the conversation.
"""

    def run(self, user_input: str, show_timing: bool = True) -> dict:
        """
        Run the agent with user input.

        Args:
            user_input: Natural language instruction from user
            show_timing: Show execution time (default: True)

        Returns:
            Dictionary with 'output', 'intermediate_steps', and 'execution_time'
        """
        start_time = time.time()

        try:
            result = self.agent_executor.invoke({"input": user_input})
            execution_time = time.time() - start_time
            result['execution_time'] = execution_time

            if show_timing and self.verbose:
                print(f"\n⏱️  Execution time: {execution_time:.2f}s")

            return result
        except Exception as e:
            execution_time = time.time() - start_time
            return {
                "output": f"Error: {str(e)}",
                "intermediate_steps": [],
                "execution_time": execution_time
            }

    def reset_memory(self):
        """Clear conversation memory."""
        self.memory.clear()
        if self.verbose:
            print("Memory cleared.")

    def get_history(self) -> list:
        """Get conversation history."""
        return self.memory.buffer_as_messages


def create_agent(
    llm: Optional[BaseChatModel] = None,
    model_name: str = "gpt-4",
    temperature: float = 0,
    verbose: bool = True,
    api_key: Optional[str] = None,
    streaming: bool = False,
    agent_type: str = "openai-functions"
) -> SpreadsheetAgent:
    """
    Factory function to create a LangChain-powered SpreadsheetAgent.

    Args:
        llm: Pre-configured LangChain LLM (optional)
        model_name: Model identifier (gpt-4, gpt-3.5-turbo, claude-3-opus, etc.)
        temperature: LLM temperature (0 = deterministic, 1 = creative)
        verbose: Enable verbose mode for debugging
        api_key: API key for the LLM provider
        streaming: Enable streaming output
        agent_type: Agent type ('openai-functions' or 'react')

    Returns:
        SpreadsheetAgent instance powered by LangChain

    Examples:
        # Using OpenAI GPT-4
        agent = create_agent(model_name="gpt-4")

        # Using Claude
        agent = create_agent(model_name="claude-3-opus-20240229")

        # Using custom LangChain LLM
        from langchain_openai import ChatOpenAI
        llm = ChatOpenAI(model="gpt-4", temperature=0.5)
        agent = create_agent(llm=llm)

        # Using ReAct agent
        agent = create_agent(agent_type="react")
    """
    return SpreadsheetAgent(
        llm=llm,
        model_name=model_name,
        temperature=temperature,
        verbose=verbose,
        api_key=api_key,
        streaming=streaming,
        agent_type=agent_type
    )


if __name__ == "__main__":
    # Example usage
    agent = create_agent(verbose=True)

    # Example interaction
    response = agent.run("Load the file data.csv")
    print("\n" + "="*50)
    print("AGENT RESPONSE:")
    print(response["output"])
