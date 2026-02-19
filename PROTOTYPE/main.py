import ahpy
early_breakfast_obesity_comparisons = {('Cranberries', 'Methi Jeera water'): 1, ('Cranberries', 'lukewarm lemon water'): 2, ('Cranberries', 'Turkish Apricots'): 48,
             ('Methi Jeera water', 'Cranberries'): 46, ('Methi Jeera water', 'lukewarm lemon water'): 2, ('Methi Jeera water', 'Turkish Apricots'): 48,
             ('lukewarm lemon water', 'Cranberries'): 46, ('lukewarm lemon water', 'Methi Jeera water'): 1, ('lukewarm lemon water', 'Turkish Apricots'): 48,
             ('Turkish Apricots', 'Cranberries'): 46, ('Turkish Apricots', 'Methi Jeera water'): 1, ('Turkish Apricots', 'lukewarm lemon water'): 2,
             }
early_breakfast_obesity = ahpy.Compare(name='Food', comparisons=early_breakfast_obesity_comparisons, precision=3, random_index='saaty')
print('early_breakfast_obesity')
print(early_breakfast_obesity.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(early_breakfast_obesity.consistency_ratio)

breakfast_obesity_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
breakfast_obesity = ahpy.Compare(name='Drinks', comparisons=breakfast_obesity_comparisons, precision=3, random_index='saaty')
print('breakfast_obesity')
print(breakfast_obesity.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(breakfast_obesity.consistency_ratio)

mid_breakfast_obesity_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
mid_breakfast_obesity = ahpy.Compare(name='Drinks', comparisons=mid_breakfast_obesity_comparisons, precision=3, random_index='saaty')
print('mid_breakfast_obesity')
print(mid_breakfast_obesity.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(mid_breakfast_obesity.consistency_ratio)

lunch_obesity_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
lunch_obesity = ahpy.Compare(name='Drinks', comparisons=lunch_obesity_comparisons, precision=3, random_index='saaty')
print('lunch_obesity')
print(lunch_obesity.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(lunch_obesity.consistency_ratio)

dinner_obesity_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
dinner_obesity = ahpy.Compare(name='Drinks', comparisons=dinner_obesity_comparisons, precision=3, random_index='saaty')
print('dinner_obesity')
print(dinner_obesity.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(dinner_obesity.consistency_ratio)

early_breakfast_diabetes_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
early_breakfast_diabetes = ahpy.Compare(name='Drinks', comparisons=early_breakfast_diabetes_comparisons, precision=3, random_index='saaty')
print('early_breakfast_diabetes')
print(early_breakfast_diabetes.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(early_breakfast_diabetes.consistency_ratio)

breakfast_diabetes_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
breakfast_diabetes = ahpy.Compare(name='Drinks', comparisons=breakfast_diabetes_comparisons, precision=3, random_index='saaty')
print('breakfast_diabetes')
print(breakfast_diabetes.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(breakfast_diabetes.consistency_ratio)

mid_breakfast_diabetes_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
mid_breakfast_diabetes = ahpy.Compare(name='Drinks', comparisons=mid_breakfast_diabetes_comparisons, precision=3, random_index='saaty')
print('mid_breakfast_diabetes')
print(mid_breakfast_diabetes.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(mid_breakfast_diabetes.consistency_ratio)

lunch_diabetes_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
lunch_diabetes = ahpy.Compare(name='Drinks', comparisons=lunch_diabetes_comparisons, precision=3, random_index='saaty')
print('lunch_diabetes')
print(lunch_diabetes.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(lunch_diabetes.consistency_ratio)

dinner_diabetes_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
dinner_diabetes = ahpy.Compare(name='Drinks', comparisons=dinner_diabetes_comparisons, precision=3, random_index='saaty')
print('dinner_diabetes')
print(dinner_diabetes.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(dinner_diabetes.consistency_ratio)

early_breakfast_healthy_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
early_breakfast_healthy = ahpy.Compare(name='Drinks', comparisons=early_breakfast_healthy_comparisons, precision=3, random_index='saaty')
print(early_breakfast_healthy)
print(early_breakfast_healthy.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(early_breakfast_healthy.consistency_ratio)

breakfast_healthy_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
breakfast_healthy = ahpy.Compare(name='Drinks', comparisons=breakfast_healthy_comparisons, precision=3, random_index='saaty')
print(breakfast_healthy)
print(breakfast_healthy.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(breakfast_healthy.consistency_ratio)

mid_breakfast_healthy_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
mid_breakfast_healthy = ahpy.Compare(name='Drinks', comparisons=mid_breakfast_healthy_comparisons, precision=3, random_index='saaty')
print('mid_breakfast_healthy')
print(mid_breakfast_healthy.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(mid_breakfast_healthy.consistency_ratio)

lunch_healthy_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
lunch_healthy = ahpy.Compare(name='Drinks', comparisons=lunch_healthy_comparisons, precision=3, random_index='saaty')
print('lunch_healthy')
print(lunch_healthy.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(lunch_healthy.consistency_ratio)

dinner_healthy_comparisons = {('coffee', 'wine'): 9, ('coffee', 'tea'): 5, ('coffee', 'beer'): 2, ('coffee', 'soda'): 1,
			 ('coffee', 'milk'): 1, ('coffee', 'water'): 1 / 2,
             ('wine', 'tea'): 1 / 3, ('wine', 'beer'): 1 / 9, ('wine', 'soda'): 1 / 9,
             ('wine', 'milk'): 1 / 9, ('wine', 'water'): 1 / 9,
             ('tea', 'beer'): 1 / 3, ('tea', 'soda'): 1 / 4, ('tea', 'milk'): 1 / 3,
             ('tea', 'water'): 1 / 9,
             ('beer', 'soda'): 1 / 2, ('beer', 'milk'): 1, ('beer', 'water'): 1 / 3,
             ('soda', 'milk'): 2, ('soda', 'water'): 1 / 2,
             ('milk', 'water'): 1 / 3}
dinner_healthy = ahpy.Compare(name='Drinks', comparisons=dinner_healthy_comparisons, precision=3, random_index='saaty')
print('dinner_healthy')
print(dinner_healthy.target_weights)
{'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
print(dinner_healthy.consistency_ratio)
