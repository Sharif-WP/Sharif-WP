
from sklearn import tree
import matplotlib.pyplot as plt


# Sample data for demonstration
x = [[0, 0], [1, 1]]
y = [0, 1]

clf = tree.DecisionTreeClassifier()
clf.fit(x, y)
tree.plot_tree(clf)
plt.show()
