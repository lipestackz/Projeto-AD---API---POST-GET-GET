from models.filme_models import Filme
from db import db
from flask import make_response, request, jsonify

def get_filmes():
    filmes = Filme.query.all()
    return jsonify({
        'mensagem': 'Lista de filmes.',
        'dados': [filme.json() for filme in filmes]
    })

def get_filme_by_id(filme_id):
    filme = db.session.get(Filme, filme_id)

    if filme:
        return jsonify({
            'mensagem': 'Filme encontrado.',
            'dados': filme.json()
        })
    else:
        return make_response(
            jsonify({'mensagem': 'Filme não encontrado.', 'dados': {}}),
            404
        )

def create_filme(filme_data):
    # validação básica
    campos = ['titulo', 'genero', 'duracao', 'ano', 'diretor']
    if not all(campo in filme_data for campo in campos):
        return make_response(
            jsonify({'mensagem': 'Dados incompletos'}),
            400
        )

    novo_filme = Filme(
        titulo=filme_data['titulo'],
        genero=filme_data['genero'],
        duracao=filme_data['duracao'],
        ano=filme_data['ano'],
        diretor=filme_data['diretor']
    )

    try:
        db.session.add(novo_filme)
        db.session.commit()
    except:
        db.session.rollback()
        return make_response(
            jsonify({'mensagem': 'Erro ao cadastrar filme'}),
            500
        )

    return jsonify({
        'mensagem': 'Filme cadastrado com sucesso.',
        'filme': novo_filme.json()
    })