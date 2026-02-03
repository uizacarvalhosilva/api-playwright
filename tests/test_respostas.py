from playwright.sync_api import sync_playwright

def test_resposta_detalhada():
    with sync_playwright() as p:
        request_context = p.request.new_context()

        response = request_context.get('https://serverest.dev/usuarios')

        assert response.ok
        ##qualquer retorno que estiver com 2 o playwright vai entender como válido

        headers = response.headers
        assert 'application/json' in headers['content-type']

        body = response.json()
        assert isinstance(body['usuarios'], list)
        assert isinstance(body['quantidade'], list)