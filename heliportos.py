import pandas as pd
from tabulate import tabulate

# Dados sobre os heliportos em Brasília
data = {
    'Heliporto': [
        'Heliporto da Polícia Civil', 'Heliporto do Palácio do Buriti',
        'Heliporto da Polícia Militar', 'Heliporto do Palácio do Planalto',
        "Congresso Nacional", "Supremo Tribunal Federal",
        "Tribunal Superior Eleitoral", "Tribunal Superior do Trabalho",
        "Tribunal de Contas da União", "Hospital de Base de Brasília",
        "Hospital Sarah Kubitschek"
    ],
    'Localização': [
        'Setor Policial', 'Praça do Buriti', 'Setor Policial',
        'Praça do Planalto', 'Esplanada dos Ministérios',
        'Setor de Clubes Esportivos Sul', 'Setor de Clubes Esportivos Sul',
        'Setor de Administração Federal Sul',
        'Setor de Administração Federal Sul', 'Setor Hospitalar Local Sul',
        'Setor de Habitações Individuais Sul'
    ]
}

# Criando o DataFrame
df = pd.DataFrame(data)

# Exibindo a tabela formatada estilo GitHub
print(tabulate(df, headers='keys', tablefmt='github'))
