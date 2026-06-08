# JARVIS Development Guide

This guide covers development workflows for working on JARVIS backend.

## Project Architecture

JARVIS is a Python FastAPI server with LangGraph agents that provides:

1. **Backend** - Python FastAPI server with LangGraph agents
2. **REST API** - HTTP endpoints for command submission and status
3. **Socket.IO** - Real-time communication for agent updates

---

## Development Mode

### Starting the Backend

Run with hot-reload enabled for development:

```bash
cd backend
python -m uvicorn backend.main:socket_app --host 127.0.0.1 --port 8001 --reload
```

Or use the convenience launcher:

```bash
start.bat
```

**Benefits:**
- Automatic reload on code changes
- Clear logging output
- Backend can be accessed by any HTTP client or custom frontend

---

## Backend Development

### Starting the Backend

```bash
cd backend
python -m uvicorn backend.main:socket_app --host 127.0.0.1 --port 8001 --reload
```

Or use the convenience script:
```bash
cd backend
start_backend.bat
```

### Backend Structure

- `agents/` - Agent implementations (orchestrator, code, research, etc.)
- `tools/` - Tool implementations used by agents
- `graph.py` - LangGraph state machine setup
- `main.py` - FastAPI server with Socket.IO
- `config.py` - Configuration and settings

### Adding a New Agent

1. Create agent file in `backend/agents/your_agent.py`
2. Define the agent function following the pattern:
```python
from langchain_core.messages import HumanMessage, SystemMessage

async def your_agent(state, emit_fn):
    await emit_fn("agent_start", {
        "agent": "your_agent",
        "message": "Starting..."
    })
    
    # Agent logic here
    
    return {
        "messages": state["messages"] + [
            HumanMessage(content="Result")
        ],
        "next": "verifier"  # or another agent
    }
```

3. Add to graph in `backend/graph.py`:
```python
from backend.agents.your_agent import your_agent

graph.add_node("your_agent", your_agent_wrapper)
graph.add_edge("orchestrator", "your_agent")
```

### Adding a New Tool

1. Create tool file in `backend/tools/your_tool.py`
2. Implement tool functions
3. Import and use in agents

### Testing Backend Independently

```bash
# Health check
curl http://localhost:8001/health

# Send command
curl -X POST http://localhost:8001/command \
  -H "Content-Type: application/json" \
  -d '{"command": "test command"}'

# Check status
curl http://localhost:8001/status
```

---

## Common Development Tasks

### Change Backend Port

Edit `backend/config.py`:
```python
PORT = 8002  # Change from 8001
```

### Add New Socket.IO Event

In `backend/main.py`:
```python
await emit_log("your_event", {
    "agent": "system",
    "data": "your data"
})
```

### Debug Socket.IO Connection

Enable Socket.IO debug logs:

```python
import logging
logging.getLogger('socketio').setLevel(logging.DEBUG)
logging.getLogger('engineio').setLevel(logging.DEBUG)
```

---

## Deployment

### Backend Deployment

```bash
cd backend
pip install -r requirements.txt

# Run with production server
gunicorn backend.main:socket_app \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8001
```

### Environment Variables

Set environment variables for production:
```bash
export GROQ_API_KEY=your_key
export HOST=0.0.0.0
export PORT=8001
```

---

## Troubleshooting

### Backend won't start
- Check Python version: `python --version` (need 3.11+)
- Verify GROQ_API_KEY is set
- Check if port 8001 is available: `netstat -an | findstr 8001`
- Install dependencies: `pip install -r requirements.txt`

### Socket.IO disconnects frequently
- Check network stability
- Increase timeout in socket config
- Verify backend is not crashing (check backend logs)

---

## Best Practices

1. **Always run backend with --reload during development** for hot-reload
2. **Test backend API independently** with curl or Postman
3. **Keep dependencies updated** but test after updates
4. **Use .env files** for configuration, never commit API keys
5. **Monitor agent logs** for debugging
6. **Test each agent independently** before integration

---

## Contributing

When making changes:

1. Test backend independently
2. Verify Socket.IO communication with test client
3. Check all API endpoints work
4. Test error handling and retries
5. Update relevant README files
6. Verify agent state transitions

---

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Socket.IO Documentation](https://socket.io/docs/)
- [Groq API Documentation](https://console.groq.com/docs)
- [Playwright Documentation](https://playwright.dev/)
