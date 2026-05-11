from flask import Flask, jsonify, request
from sqlalchemy import create_engine, Column, Integer, String, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Database configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/usuarios')
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
Base = declarative_base()
Session = sessionmaker(bind=engine)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

@app.route('/ready', methods=['GET'])
def ready():
    try:
        session = Session()
        session.execute(text('SELECT 1'))
        session.close()
        return jsonify({'status': 'ready'}), 200
    except Exception as e:
        logger.error(f"Database not ready: {e}")
        return jsonify({'status': 'not ready'}), 503

@app.route('/usuarios', methods=['GET'])
def list_usuarios():
    return jsonify({'usuarios': [], 'total': 0}), 200

@app.route('/usuarios', methods=['POST'])
def create_usuario():
    data = request.get_json()
    return jsonify({'id': 1, 'nombre': data.get('nombre')}), 201

@app.route('/usuarios/<int:user_id>', methods=['GET'])
def get_usuario(user_id):
    return jsonify({'id': user_id, 'nombre': 'Usuario'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
