# Cadastro de Clientes
Projeto SENAI: CRUD, busca e interface. Python, Flask, SQLite e HTML/CSS.

## Como executar no Windows
1. Instale Python 3.10 ou superior (marque Add Python to PATH) e Visual Studio Code.
2. Extraia o ZIP e abra a pasta CadastroClientes no VS Code (Arquivo > Abrir Pasta).
3. Abra Terminal > Novo Terminal e execute:

```bash
python -m pip install -r requirements.txt
python app.py
```

Se python não funcionar, tente py no lugar de python.
4. Abra http://127.0.0.1:5000 no navegador. Para parar, pressione Ctrl+C no terminal.

## Banco de dados
O SQLite já vem com Python. O arquivo clientes.db e a tabela clientes (id, nome, telefone) são criados automaticamente ao iniciar app.py. Não é necessário configurar senha ou servidor. Os dados permanecem após fechar o programa.

## Como usar
- Digite nome e telefone e clique em Salvar.
- A tabela lista os registros.
- Clique em Editar, altere os campos e salve.
- Clique em Excluir e confirme.
- Digite nome ou telefone na busca e clique em Buscar. Limpar mostra todos.

## Arquivos
- app.py: servidor, banco de dados e operações CRUD.
- templates/index.html: interface HTML e CSS.
- requirements.txt: dependência Flask.

## Entrega
Publique os arquivos em um repositório GitHub e envie o link. Grave um vídeo curto demonstrando cadastro, listagem, edição, busca e exclusão. Envie o link do vídeo junto com o repositório.
