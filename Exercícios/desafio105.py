def notas(*valores, sit=False):
    """
    -> Função para analizar notas e situações de vários alunos.
    :param valores: um ou mais notas dos alunos (várias)
    :param sit: (opcional) mostra ou não a situação.
    :return: dicionário com várias informações sobre a turma.
    """
    dic = {}
    dic['total'] = len(valores)
    dic['maior'] = max(valores)
    dic['menor'] = min(valores)
    dic['media'] = media = (sum(valores)/ len(valores))

    if sit:
        if media >= 7:
            p = 'BOA'
        elif media >= 5:
            p = 'RAZOÁVEL'
        else:
            p = 'RUIM'
        dic['situação'] =  p
    return dic

resp = notas(5.5, 2.5, 10, 6.5, sit=True)
print(resp)
#help(notas)