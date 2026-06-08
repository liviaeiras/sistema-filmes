#!/bin/bash

echo "Aplicando as migracoes no banco de dados..."
python manage.py migrate

echo "Iniciando o servidor Django..."
exec "$@"
