alunos = [
{
    "Nome": "Matheus",
    "Ano": 1,
    "Notas": [5.5, 2.2, 2.0] 
},
{
    "Nome": "Ana",
    "Ano": 1,
    "Notas": [3.5, 9.0, 7.0]
},
{
    "Nome": "Carlos",
    "Ano": 2,
    "Notas": [8.5, 8.0, 9.5]
},
{
    "Nome": "José",
    "Ano": 3,
    "Notas": [10.0, 9.0, 5.5]
}
]

def calcular_media(notas):
    """
    Realiza o calculo da médio do aluno.
    Args:
        notas (list): Uma lista contendo números (floats) correspondentes às notas.
    Returns:
    A média, em float, calculada das notas ou 0 se a lista estiver vazia.
    """
    if not notas:
        return 0
    return sum(notas) / len(notas)

# Verifica a situação do aluno, se está aprovado ou não
def verificar_aprovacao(media, media_minima=7.0):
    """
    Verifica o status doa aluno, aprovado ou reprovado.
    Args:
        media (float): A média obtida pelo estudante.
        media_minima (float, opcional): A nota mínima necessária para aprovação. O padrão é 7.0.
    Returns:
        Retorna 'Aprovado' se a média for maior ou igual à mínima, caso contrário retorna 'Reprovado'.
    """
    if media >= media_minima:
        return "Aprovado"
    else:
        return "Reprovado"

def gerar_relatorio(alunos):
    print("--- RELATÓRIO ACADÊMICO ---")
    # EXIBIÇÃO - exibi informações dos alunos do dicionário e resultados das funções anteriores
    for aluno in alunos:
        nome = aluno["Nome"]
        ano = aluno["Ano"]
        notas = aluno["Notas"]
        media = calcular_media(notas)
        situacao =verificar_aprovacao(media)
        print("=" * 30)
        print(f"Aluno: {nome} | ano: {ano}")
        print(f"Media obtida: {media:.1f} \n Situação: {situacao}")
        print("=" * 30)

if __name__ == '__main__':
    # Aciona o relatório completo com a lista de estudantes
    gerar_relatorio(alunos)