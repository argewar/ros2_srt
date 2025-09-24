from setuptools import find_packages, setup

package_name = 'ex_2'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='rbe-01',
    maintainer_email='arge.unb@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'publica_numeros = ex_2.ex_numero:main',
            'recebe_numeros = ex_2.multiplica:main',
            'ex_texto = ex_2.ex_texto:main',
            'ex_texto_sub = ex_2.ex_texto_sub:main',
            'registra_posicao = ex_2.registra_posicao:main',
            'executa_quadrado = ex_2.executa_quadrado:main',
            'procura_xy = ex_2.procura_xy:main',
        ],
    },
)
