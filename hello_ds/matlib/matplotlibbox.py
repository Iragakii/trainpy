import matplotlib.pyplot as plt 


data = [42, 7, 93, 18, 65, 38]
sort_data = [7 , 18 , 38 , 42 , 65 , 93 ]

q1 = (sort_data[0] + sort_data[1] + sort_data[2]) /3
q2 = (sort_data[3] + sort_data[4] + sort_data[5]) /3
medium = (sort_data[2] +sort_data[3]) / 2
fig, ax = plt.subplots(figsize=(6, 5))
plt.boxplot(    data,
    notch=True,             # có rãnh ở giữa (median)
    patch_artist=True,      # tô màu hộp
    boxprops=dict(facecolor='lightblue', color='blue' ,),
    medianprops=dict(color='red', linewidth=2),
    whiskerprops=dict(color='green', linewidth=1.5),
    capprops=dict(color='black'),   
    flierprops=dict(marker='o', color='orange', alpha=0.5))
ax.text(1.1 , q1 , 21 , fontsize = 10)
ax.text(1.1 , medium , 40 , fontsize = 10)
ax.text(1.1 , q2 , 65, fontsize = 10)

plt.show()
