from playwright.sync_api import Playwright, sync_playwright

def test_primeiro_listar_usuarios():
    with sync_playwright() as p:
        request_context = p.request.new_context()

        response = request_context.get('https://serverest.dev/usuarios')

        assert response.status == 200

        data = response.json()
        ##verificar o que está dentro do retorno
        assert "usuarios" in data

        ##verificar o  que tivemos de retorno
        print(data)
