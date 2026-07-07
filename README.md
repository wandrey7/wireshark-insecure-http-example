# Wireshark - HTTP Inseguro (Cenário B)

Exemplo prático de interceptação de credenciais enviadas via HTTP em texto plano usando **Wireshark**.

## Objetivo

Demonstrar como senhas são transmitidas em texto claro em conexões HTTP não criptografadas, evidenciando a importância do HTTPS.

## Arquivos

| Arquivo       | Descrição                                      |
|---------------|------------------------------------------------|
| `server.py`   | Servidor HTTP simples (Python 3, sem dependências) |
| `login.html`  | Página de login com formulário POST             |

## Como usar

### 1. Iniciar o servidor

```bash
python3 server.py
```

O servidor estará disponível em: **http://localhost:8080**

### 2. Acessar no navegador

Abra **http://localhost:8080** e preencha o formulário de login com qualquer credencial.

### 3. Capturar no Wireshark

1. Abra o **Wireshark** e selecione a interface de rede ativa
2. Aplique o filtro: `tcp.port == 8080`
3. Clique em **Start** para iniciar a captura
4. Volte ao navegador e faça o login
5. Volte ao Wireshark e clique em **Stop**
6. Clique com o botão direito em qualquer pacote HTTP → **Follow** → **HTTP Stream**

### 4. Observar os dados

No HTTP Stream você verá as credenciais enviadas em texto claro:

```
usuario=admin&senha=MinhaS1nh@
```

## Captura de tela esperada

No "Follow HTTP Stream" do Wireshark, a linha com os dados POST aparece como:

```
POST /login HTTP/1.1
Content-Type: application/x-www-form-urlencoded

usuario=admin&senha=MinhaS1nh@
```

## Requisitos

- Python 3.6+
- Wireshark instalado

## Licença

Para fins educacionais.
