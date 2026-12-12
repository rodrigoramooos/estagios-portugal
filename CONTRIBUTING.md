# Como contribuir

Obrigado por ajudares! Adicionar ou atualizar um programa demora cerca de 2 minutos e faz-se todo no browser.

## ✅ O que entra na lista

- Programas de **trainee, graduate, estágio profissional, estágio curricular ou estágio de verão**
- Com local de trabalho **em Portugal** (ou remoto a partir de Portugal)
- Destinados a **estudantes ou recém-graduados**
- Com uma **página oficial** da empresa ou entidade (não links de agregadores de emprego)

Não entram: vagas de emprego normais, estágios não remunerados sem página oficial, anúncios de agências de recrutamento.

## ➕ Adicionar um programa novo

1. Cria uma conta gratuita no [GitHub](https://github.com/signup), se ainda não tiveres.
2. Abre a pasta [`data/programmes`](data/programmes) deste repositório.
3. Clica em **Add file → Create new file**.
4. Escreve o nome do ficheiro no formato `empresa--programa.yaml`, em minúsculas, sem acentos e com hífens.
   Exemplo: `banco-de-portugal--estagios-de-verao.yaml`
5. Copia o [modelo](templates/programa.yaml), cola-o e preenche os campos.
6. Clica em **Commit changes...** e depois em **Propose changes**.
7. Na página seguinte, clica em **Create pull request**.

Pronto! O GitHub cria automaticamente uma cópia (fork) na tua conta. A validação automática verifica o ficheiro em segundos. Se algo estiver mal, aparece uma mensagem a explicar o quê. Corrige o ficheiro no mesmo pull request.

## ✏️ Atualizar um programa existente

As datas mudam todos os anos, por isso esta é uma das ajudas mais úteis.

1. Abre o ficheiro do programa em [`data/programmes`](data/programmes).
2. Clica no ícone do lápis (**Edit this file**).
3. Atualiza `opens`, `deadline`, `link` e `last_verified` (a data de hoje).
4. Clica em **Commit changes...**, depois **Propose changes** e **Create pull request**.

## 📏 Regras

- **Não edites o `README.md` à mão.** As tabelas são geradas automaticamente a partir dos ficheiros em `data/programmes`.
- **Um programa por ficheiro**, e um programa por pull request, para a revisão ser rápida.
- **Só informação pública e factual**, copiada da página oficial. Na dúvida sobre um valor, usa `null`.
- **Datas no formato AAAA-MM-DD**, ex.: `2027-03-31`.
- Põe o teu username do GitHub em `added_by`. É assim que apareces nos créditos.

## 🧑‍💻 Para quem prefere trabalhar localmente

```bash
pip install -r requirements.txt
python scripts/validate.py       # verifica todos os ficheiros
python scripts/build_readme.py   # gera as tabelas do README (não é preciso no PR)
```

## 🤝 Código de conduta

Sê simpático e construtivo. Este é um projeto feito por estudantes, para estudantes.
