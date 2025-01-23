
import plotly.graph_objects as go

source = [0,0, 3, 3]
target = [1,2, 2, 1]
value = [1, 2, 3, 4, 0.5, 1, 1]
label  =['A', 'B', 'C', 'D', 'E']
# number of labels = number of distinct nodes

link = {'source': source, 'target': target, 'value': value}
node = {'label': label, 'pad' : 50 , 'thickness' : 50}
# pad = min distance btw two nodes on top of each other

sk = go.Sankey(link=link)
fig = go.Figure(sk)
fig.show()