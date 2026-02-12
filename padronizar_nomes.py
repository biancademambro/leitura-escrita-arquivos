# 1. Abrir o arquivo nomes.txt 
with open('nomes.txt', 'r', encoding='utf-8' ) as arquivo_nomes:
    #2. Ler o documento
    nomes = arquivo_nomes.readlines()

with open('nomes_padronizdos.txt', 'w', encoding='utf-8') as arquivo_saida:
    # 3. Percorrer nomes
    for nome in nomes:
        # 4. Escrever a linha com nome convertido
        # STRIP -> Remover linhas vazias
        # UPPER -> TORNAR TUDO CAIXA ALTA
        arquivo_saida.write(nome.strip().upper())



print("Arquivo criado com sucesso!")