from flask import Blueprint, jsonify, request
from controller.tarefa_controller import TarefaController

tarefas_bp = Blueprint('tarefas', __name__)

@tarefas_bp.route('/api/tarefas/<int:tarefa_id>', methods=['GET'])
def get_listar_tarefas():
    return jsonify([tarefa.to_dict() for tarefa in TarefaController.get_listar_tarefas()])

@tarefas_bp.route('/api/tarefas/<int:tarefa_id>', methods=['GET'])
def get_tarefa_id(tarefa_id):
    tarefa = TarefaController.get_listar_tarefa_id(tarefa_id)
    if tarefa:
        return jsonify(tarefa.to_dict())
    return jsonify({'mensagem': 'Tarefa não encontrada'}), 404

@tarefas_bp.route('/api/criar_tarefas', methods=['POST'])
def criar_tarefa():
    dados = request.get_json()
    id = dados.get('id')
    titulo = dados.get('titulo')
    concluida = dados.get('concluida', False)
    tarefa = TarefaController.criar_tarefa(id, {'titulo': titulo}, concluida)
    nova_tarefa = TarefaController.post_criar_tarefa(id, {'titulo': titulo}, concluida)
    return jsonify(nova_tarefa.to_dict()), 201