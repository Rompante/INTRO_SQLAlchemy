# INTRO_SQLAlchemy

# Criar e ativar um ambiente virtual
Codespace -> python -m venv nome_ambiente_virtual
Vs code -> py -m venv nome_ambiente_virtual

# ativar o ambiente virtual
Codespace -> . nome_ambiente_virtual/bin/activate
Vs code -> nome_ambiente/bin/activete

# Instalar de módulo no phyton -> pip
pip install sqlalchemy alembic
pip install --upgrade pip
# SQL ALCHEMY
# ALEMBIC -> Migrar os dados para a dase de dados 

# Criar ficheiro com listagem dos modulos do projeto
pip freeze > requirementes.txt

# Instalar os modulos a pertir do riquirements.txt
pip install -r requirements.txt

# Ativar chaves estrangieras no splite
@event.listens_for(db, "connect")
def eneble_foreign(dbapi_connection, connection_record):
    cursor = dbapi_connection,cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

# Inicializar o alembic
alembic init alembic
    # Cria a pasta almbic
    # Cria o ficheiro alembic.ini
# Configurar o almbic.ini com a base de dados que vai ficar associada
# Configuarar env.py

# Criar o ficheiro de configuração
alembic revision --autogenerate -m "Mensagem explicativa"
# Migrar para a base de dados 
alembic upgrade head