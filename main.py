from graphviz import Digraph

sql = Digraph('DER')
sql.attr(rankdir='LR')
sql.attr('node', shape='record')

sql.node('Usuario', '{Usuario|id_usuario PK\lnome\lemail\lcpf\lid_endereco FK\l}')

sql.node('Endereco', '{Endereco|id_endereco PK\lrua\lnumero\lcidade\lestado\lcep\l}')

sql.node('Estudio', '{Estudio|id_estudio PK\lnome\l}')

sql.node('Conteudo', '{Conteudo|id_conteudo PK\ltitulo\lgenero\lano\lid_estudio FK\l}')

sql.node('Visualizacao', '{Visualizacao|id_visualizacao PK\lid_usuario FK\lid_conteudo FK\ltempo_visualizacao\l}')

sql.edge('Usuario', 'Endereco', label='1:1')
sql.edge('Conteudo', 'Estudio', label='N:1')
sql.edge('Visualizacao', 'Usuario', label='N:1')
sql.edge('Visualizacao', 'Conteudo', label='N:1')

# Gerar imagem
sql.render('der_streaming', format='png', view=True)

print('DER criado com sucesso!')