# Conversor de Imagens (CLI)

Aplicação em Python que converte **uma imagem por vez** de um formato para outro (por exemplo, PNG para JPG), via linha de comando.

- Linguagem: Python
- Gerenciador de dependências: `pip` + `requirements.txt`
- Dependências principais:
  - `Pillow` – manipulação e conversão de imagens
  - `click` – interface de linha de comando (CLI)
  - `rich` – saída colorida no terminal

---

## Como instalar as dependências (localmente)

No diretório do projeto (`conversor-imagens`):

```bash
pip install -r requirements.txt
```

---

## Como usar (executar localmente)

Exemplo de uso básico:

```bash
python app.py --input caminho/para/imagem.png --output-format jpg
```

- `--input` / `-i`: caminho do arquivo de imagem de entrada
- `--output-format` / `-f`: formato de saída desejado (`jpg`, `png`, etc.)

O programa irá gerar um novo arquivo no mesmo diretório da imagem de entrada, com o sufixo `_converted` no nome. Exemplo:

- Entrada: `foto.png`
- Saída: `foto_converted.jpg`

---

## Execução com Docker

### 1. Construir a imagem Docker

No diretório do projeto:

```bash
docker build -t conversor-imagens:1.0.0 .
```

### 2. Executar o contêiner

Mapeando o diretório atual com imagens para dentro do contêiner.

**No PowerShell (Windows):**

```powershell
docker run --rm -v "${PWD}:/app" conversor-imagens:1.0.0 `
  --input imagem.png `
  --output-format jpg
```

> No PowerShell, `${PWD}` representa o diretório atual.

- Coloque o arquivo de imagem (por exemplo, `imagem.png`) dentro da pasta do projeto.
- O arquivo convertido será gerado no mesmo diretório, com o sufixo `_converted`.

---

## Git, Versionamento e Boas Práticas (resumo)

- Modelo de branches inspirado em **git-flow**:
  - `main`: branch principal, código estável.
  - `develop`: branch de desenvolvimento.
  - `feature/*`: branches para novas funcionalidades.
- Integração com `main` via **Pull Request** usando **Squash & Merge**.
- Commits seguindo **Conventional Commits**, por exemplo:
  - `feat: adicionar conversão de png para jpg`
  - `fix: corrigir tratamento de formato inválido`
- Versionamento seguindo **SemVer** (ex.: `1.0.0`, `1.1.0`, `2.0.0`) usando **tags** ou **releases** no GitHub.

---

## Exemplo de fluxo de trabalho (git-flow simplificado)

1. Criar a branch de desenvolvimento a partir da `main`:
   ```bash
   git checkout -b develop
   ```
2. Para uma nova funcionalidade, criar uma branch de feature:
   ```bash
   git checkout -b feature/conversao-basica
   ```
3. Fazer commits seguindo Conventional Commits.
4. Abrir um Pull Request da branch de feature para `develop` ou para `main` (dependendo da estratégia definida pelo grupo) e usar **Squash & Merge**.
5. Após uma versão estável na `main`, criar uma tag SemVer:
   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```

---

Este README deve ser adaptado pelo grupo com o link do repositório no GitHub e quaisquer detalhes adicionais necessários para a apresentação.
