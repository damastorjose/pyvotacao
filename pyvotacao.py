total_votos = 0     #conta o total de votos
candidatos = dict() #{'candidato': 'votos'}

with open('dados_eleicao.csv', 'r', encoding='utf8') as arquivo:
    next(arquivo)
    for linha in arquivo:
        candidato = linha.strip().split(',')[2]
        total_votos += 1

        # Contabiliza o voto no dicionário (soma +1 se já existe, ou inicia com 1 se for o primeiro)
        if candidato in candidatos:
            candidatos[candidato] += 1
        else:
            candidatos[candidato] = 1

#cria o arquivo de texto de saída em modo de escrita ('w') para salvar o relatório
with open('resultado.txt', 'w', encoding='utf8') as saida:
    saida.write('Resultados Eleitorais\n')
    saida.write(f"{'-' * 25}\n")
    saida.write(f'Total de votos: {total_votos}\n')
    saida.write(f"{'-' * 25}\n")

    # Ordena os candidatos pela quantidade de votos (item[1]) em ordem decrescente
    ranking = dict(sorted(candidatos.items(), key=lambda item: item[1], reverse=True))

    for nome, votos in ranking.items():
        saida.write(f'{nome}: {(votos / total_votos) * 100:.1f}% ({votos})\n') 

    saida.write(f"{'-' * 25}\n")
    saida.write(f'Vencedor: {next(iter(ranking))}\n')
    saida.write(f"{'-' * 25}\n")
