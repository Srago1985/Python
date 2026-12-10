import uvicorn

#logs levels
# Available levels: "critical", "error", "warning", "info", "debug", "trace"


if __name__ == "__main__":
    uvicorn.run(
        "main:app", 
        host="0.0.0.0", 
        port=8000, 
        reload=False,
        log_level="debug",
        workers=4
    )

