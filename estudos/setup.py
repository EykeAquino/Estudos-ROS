from setuptools import find_packages, setup

package_name = 'estudos'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='EykeAquino',
    maintainer_email='EykeAquino@users.noreply.github.com',
    description='Controle de giro e altura via ROS 2 e Arduino',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'rotacao = estudos.rotacao:main',
            'altura = estudos.altura:main',
            'controlador = estudos.controlador:main',
        ],
    },
)
