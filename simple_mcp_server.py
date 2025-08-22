#!/usr/bin/env python3
import uvicorn
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title='Simple MCP Server', version='1.0.0')

app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])

@app.get('/')
async def root():
    return {'message': 'Simple MCP Server', 'version': '1.0.0', 'status': 'running'}

@app.get('/health')
async def health_check():
    return {'status': 'healthy', 'service': 'Simple MCP Server', 'version': '1.0.0'}

@app.get('/status')
async def status():
    return {'status': 'running', 'version': '1.0.0'}

if __name__ == '__main__':
    logger.info('Starting Simple MCP Server...')
    uvicorn.run('simple_mcp_server:app', host='0.0.0.0', port=8001, reload=True)
