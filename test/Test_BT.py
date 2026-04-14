import pandas as pd
import numpy as np
#tạo một Series chứa dữ liệu dân số
population_dict = {'TP.HCM': 8993, 'Hanoi': 8053, 'Lam Dong': np.nan,
'Quang Tri': None}
population = pd.Series(population_dict)
print(population)
pmoi=population.fillna(30)
print("Sau khi điền:")
print(pmoi)