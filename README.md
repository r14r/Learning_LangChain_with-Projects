# Learning LangChain with Projects

A comprehensive repository of Streamlit applications demonstrating LangChain concepts from beginner to expert level.

## 📚 Repository Structure

This repository contains **30 complete examples** organized into three difficulty levels:

```
Learning_LangChain_with-Projects/
├── Beginner/           # 10 foundational examples
├── Advanced/           # 10 intermediate examples
├── Expert/             # 10 advanced examples
└── requirements.txt    # All dependencies
```

Each example includes:
- ✅ `app.py` - Fully functional Streamlit application
- ✅ `specifications.md` - Detailed specifications and usage guide
- ✅ `test.py` - 10 unit tests for validation
- ✅ `screenshot.md` - Placeholder for app screenshots

## 🎯 Beginner Level Examples

| Example | Topic | Description |
|---------|-------|-------------|
| 01 | Simple LLM Chat | Basic chatbot using LangChain and OpenAI |
| 02 | Text Summarization | Summarize long texts using different chain types |
| 03 | Question Answering | Context-based Q&A system |
| 04 | Prompt Templates | Learn reusable prompt templates |
| 05 | Chain Basics | Understanding chain operations |
| 06 | Memory in Conversations | Chatbot with conversation memory |
| 07 | Document Loader | Load documents from various sources |
| 08 | Text Splitter | Split long texts into chunks |
| 09 | Embeddings Visualization | Visualize text embeddings in 2D/3D |
| 10 | Simple Retrieval QA | Question answering over documents |

## 🚀 Advanced Level Examples

| Example | Topic | Description |
|---------|-------|-------------|
| 01 | Multi-Chain Application | Combine multiple chains for complex workflows |
| 02 | Agent with Tools | Agents that use tools autonomously |
| 03 | Vector Store RAG | Retrieval-Augmented Generation with vector stores |
| 04 | Custom Chain | Build custom LangChain chains |
| 05 | Conversation Buffer Memory | Advanced memory management |
| 06 | API Chain | Integrate external APIs |
| 07 | SQL Database Agent | Query databases with natural language |
| 08 | Document QA with Sources | QA with source attribution |
| 09 | Structured Output Parser | Parse LLM outputs into structured formats |
| 10 | Callbacks and Streaming | Real-time streaming responses |

## ⚡ Expert Level Examples

| Example | Topic | Description |
|---------|-------|-------------|
| 01 | Custom Agent Multiple Tools | Advanced agent with custom tools |
| 02 | Advanced RAG with Re-ranking | RAG with document re-ranking |
| 03 | Multi-Modal Chain | Handle multiple input types |
| 04 | Custom Memory Implementation | Build custom memory systems |
| 05 | LangChain Expression Language | LCEL for advanced workflows |
| 06 | Self-Querying Retriever | Metadata-based retrieval |
| 07 | Autonomous Agent Loop | Self-directed agent systems |
| 08 | Chain-of-Thought Reasoning | Advanced reasoning patterns |
| 09 | Document Comparison System | Compare and analyze documents |
| 10 | Production RAG Pipeline | Production-ready RAG system |

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/r14r/Learning_LangChain_with-Projects.git
cd Learning_LangChain_with-Projects
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up API keys**
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
SERPAPI_API_KEY=your_serpapi_key_here  # Optional for some examples
```

## 🚀 Running Examples

Navigate to any example directory and run:

```bash
cd Beginner/Example_01_Simple_LLM_Chat
streamlit run app.py
```

Or run from the root directory:

```bash
streamlit run Beginner/Example_01_Simple_LLM_Chat/app.py
```

The app will open in your default browser at `http://localhost:8501`

## 🧪 Running Tests

Each example includes 10 unit tests. To run tests:

```bash
# Test a specific example
cd Beginner/Example_01_Simple_LLM_Chat
pytest test.py -v

# Run all tests in a level
pytest Beginner/*/test.py -v

# Run all tests in the repository
pytest **/test.py -v
```

## 📖 Learning Path

### For Beginners
1. Start with **Example 01** (Simple LLM Chat)
2. Progress through examples 02-05 to learn core concepts
3. Complete examples 06-10 to understand document processing

### For Intermediate Users
1. Review Beginner examples if needed
2. Work through Advanced examples 01-05 for complex workflows
3. Complete examples 06-10 for production patterns

### For Advanced Users
1. Jump to Expert level examples
2. Study production-ready implementations
3. Adapt patterns for your use cases

## 📋 Key Dependencies

- **streamlit** - Web application framework
- **langchain** - LangChain framework
- **langchain-openai** - OpenAI integration
- **openai** - OpenAI API client
- **faiss-cpu** - Vector similarity search
- **chromadb** - Vector database
- **pypdf** - PDF processing
- **tiktoken** - Token counting
- **pandas** - Data manipulation
- **plotly** - Interactive visualizations

See `requirements.txt` for complete list.

## 🎓 Concepts Covered

### Core LangChain Concepts
- LLMs and Chat Models
- Prompt Templates
- Chains (LLMChain, SequentialChain, etc.)
- Agents and Tools
- Memory Systems
- Document Loaders
- Text Splitters
- Embeddings and Vector Stores
- Retrievers

### Advanced Patterns
- Retrieval-Augmented Generation (RAG)
- Multi-step reasoning
- Tool integration
- Custom chains and agents
- Streaming responses
- Error handling
- Production optimization

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Example Structure

Each example follows a consistent structure:

```
Example_XX_Name/
├── app.py              # Streamlit application
├── specifications.md   # Detailed specifications
├── test.py            # Unit tests (10 tests)
└── screenshot.md      # Screenshot placeholder
```

## ⚠️ Important Notes

- **API Keys**: Most examples require an OpenAI API key. Some may need additional keys (SerpAPI, etc.)
- **Costs**: Using OpenAI APIs incurs costs. Monitor your usage.
- **Rate Limits**: Be aware of API rate limits when running examples.
- **Screenshots**: Generate screenshots by running apps and taking screenshots of the UI.

## 🔗 Resources

- [LangChain Documentation](https://python.langchain.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenAI API Documentation](https://platform.openai.com/docs)

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**r14r**

- GitHub: [@r14r](https://github.com/r14r)

## 🌟 Acknowledgments

- LangChain team for the amazing framework
- Streamlit for the intuitive web framework
- OpenAI for the powerful language models
- All contributors to this project

---

**Happy Learning! 🎉**

Start with the Beginner examples and work your way up to become a LangChain expert!