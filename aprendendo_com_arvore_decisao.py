from sklearn import tree
import matplotlib.pyplot as plt
# Dados de treinamento 
X = [[2,2], [4,4], [1,1], [5,5]]
Y = ['T', 'F', 'T','F']
clf = tree.DecisionTreeClassifier(criterion='entropy') #Criando classificador  usando Entropia(Ganho de informação)
#Treinamento do modelo
clf = clf.fit(X, Y)
#Teste do modelo

#Resultado da predição:
# array(['T'])

print("Predição para [1.5, 1.5]:", clf.predict([[1.5, 1.5]]))
print("Predição para [4.5, 4.5]:", clf.predict([[4.5, 4.5]]))

tree.plot_tree(clf)
plt.show()
