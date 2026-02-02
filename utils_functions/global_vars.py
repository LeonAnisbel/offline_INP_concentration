type = 'B24bend' #'McCluskey18' #
file_name_base = '/work/bb1005/b381361/my_experiments/ac3_arctic/'
output_dir = './INP/Marine/'
threshold = {'McCluskey18':{'global_vm': [1e-8, 1e-4],
                            'arctic_vm': 1e-5},
             'B24bend':{'global_vm': [1e-5, 1e-1],
                        'arctic_vm': 0.003},}
poly_only=True
if poly_only:
    specie_name = 'poly_only'
else:
    specie_name = 'total_moa'