from database.connection import get_database


def get_collection(name):
    if not name:
        raise ValueError('O nome da colecao e obrigatorio.')
    return get_database()[name]
