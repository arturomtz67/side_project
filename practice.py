import matplotlib.pyplot as plt

# Making a chart with matplotlib always starts by calling the plt.subplots() function:
fig, ax = plt.subplots()
# 2. Fill the axes (ax)
ax.scatter([1,2,3,4,5], [2,3,1,4,5], color= "firebrick")
# 3. plt.show() is always the last step, allowing to actually draw something on the screen
plt.show()



x = [1, 2, 3, 4, 5]
y = [2, 5, 3, 4, 2]

fig, ax = plt.subplots(figsize=(4,3))
ax.plot(
  x, y,
  color="lightgrey",
  linewidth=2,
  zorder=1
)
ax.scatter(
  x, y,
  color="#69b3a2",
  linewidth=1,
  edgecolor="black",
  zorder=2
)
plt.show()


x = [6, 2, 3, 4, 5]
labels = ["matplotlib", "ggplot2", "plotnine", "D3.js", "PowerBI"]

fig, ax = plt.subplots()
ax.pie(x, labels=labels)
plt.show()



