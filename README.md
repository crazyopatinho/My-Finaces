```markdown
# 💰 MyFinance Dashboard
> **A sua consciência financeira em tempo real, direto no navegador.**

Este projeto nasceu da ideia de simplificar o controle de gastos. Esqueça planilhas complicadas ou cadernos perdidos. Aqui, a matemática pesada fica com o **Python**, enquanto você foca no que importa: o seu saldo.

---

## 🌟 Sobre o Projeto
O **MyFinance** é uma aplicação *Full Stack* de alta performance que separa o visual (Frontend) da inteligência (Backend). 

* **O que ele faz?** Ele transforma registros de entradas e saídas em um gráfico visual interativo.
* **Por que é diferente?** Ele não recarrega a página. Tudo acontece de forma fluida através de requisições assíncronas (API REST).
* **Tecnologias:** HTML5, CSS3 (Responsivo), JavaScript (Chart.js) e Python (Flask).



---

## 🏠 Como usar na Vida Real (Para o Usuário Comum)
Se você quer apenas organizar sua vida financeira, o uso é totalmente intuitivo e livre de códigos:

1. **Acesse o Site:** Abra o link do dashboard no seu navegador favorito.
2. **Registre o Momento:** Acabou de receber um Pix ou pagou uma conta? Vá direto ao formulário.
3. **Preencha e Salve:** Digite a descrição (ex: Aluguel), o valor (ex: 1200.00) e selecione se é uma **Entrada** ou **Saída**.
4. **Analise o Painel:** - **Verde:** Suas receitas acumuladas.
   - **Vermelho:** Seus gastos totais.
   - **Azul:** O que sobrou no seu bolso.
5. **Gráfico de Pizza:** Olhe para o gráfico para entender visualmente se você está gastando mais do que ganha de forma instantânea.

---

## 💻 Como usar em forma de Programação (Developer Mode)
Para rodar este projeto localmente e entender a engenharia por trás, siga os passos abaixo:

### 1. Preparando o Motor (Backend)
Você precisará do Python instalado. Instale as bibliotecas necessárias:
```bash
pip install flask flask-cors

```

Em seguida, inicie o servidor de API:

```bash
python app.py

```

### 2. Ligando a Interface (Frontend)

Com o servidor rodando em `http://127.0.0.1:5000`, basta abrir o arquivo `index.html` em seu navegador. O JavaScript fará o `fetch()` automático para buscar os dados.

### 3. Detalhes Técnicos

* **Comunicação:** O site utiliza JSON para conversar com o Python.
* **CORS:** O servidor está configurado para aceitar requisições de origens diferentes, permitindo que o frontend e o backend fiquem hospedados separadamente.
* **Responsividade:** O layout utiliza CSS Grid e Media Queries para se adaptar a qualquer tamanho de tela.

---

## 🎨 Design Mobile & Desktop

O design foi projetado para ser **limpo e adaptável**:

* **No PC:** Experiência completa com gráficos e formulários lado a lado.
* **No Celular:** Interface verticalizada, facilitando o preenchimento rápido enquanto você está na rua.

---

## ⚖️ Créditos e Direitos

Este projeto foi desenvolvido com foco em modernidade, performance e facilidade de uso.

**Todos os direitos reservados para: Crazy.**

> *Transformando linhas de código em soluções inteligentes para a vida real.*

---

✨ **Gostou do MyFinance?** Sinta-se à vontade para clonar, sugerir melhorias ou dar uma estrela no repositório!