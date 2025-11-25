#!/bin/bash

# Script para iniciar ngrok y exponer el servidor local
# Uso: ./iniciar-ngrok.sh

echo "🌐 Configurando ngrok..."
echo "========================"

# Verificar si ngrok está instalado
if ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok no está instalado"
    echo ""
    echo "📥 Para instalar ngrok:"
    echo "   1. Descarga desde: https://ngrok.com/download"
    echo "   2. O instala con: brew install ngrok/ngrok/ngrok"
    echo ""
    exit 1
fi

# Verificar si el servidor está corriendo
if ! curl -s http://127.0.0.1:8000 > /dev/null 2>&1; then
    echo "⚠️  El servidor no está corriendo en http://127.0.0.1:8000"
    echo "   Por favor, inicia el servidor primero:"
    echo "   source venv/bin/activate && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"
    echo ""
    exit 1
fi

echo "✅ Servidor detectado en http://127.0.0.1:8000"
echo ""
echo "🌐 Iniciando túnel ngrok..."
echo ""
echo "📋 IMPORTANTE:"
echo "   - La URL pública aparecerá en unos segundos"
echo "   - Usa esa URL en WordPress: https://TU_URL.ngrok-free.app/api/leads/"
echo "   - Método: POST (no GET)"
echo "   - Content-Type: application/json"
echo ""
echo "💡 Presiona Ctrl+C para detener ngrok"
echo ""

# Iniciar ngrok en el puerto 8000
ngrok http 8000

