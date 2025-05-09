def setup_libraries():
    """
    Configura e instala (se necessário) todas as bibliotecas necessárias, armazenando-as em um dicionário
    para uso em outras funções da pipeline. Inclui dependências indiretas para garantir compatibilidade.

    Returns:
        dict: Dicionário contendo as bibliotecas importadas e listas de colunas/configurações.

    Raises:
        ImportError: Se alguma biblioteca não puder ser importada após instalação.
        SystemExit: Se a instalação falhar, o script será encerrado.
    """
    # Importar bibliotecas necessárias para a função
    import importlib
    import subprocess
    import sys

    # Dicionário de bibliotecas não padrão: {nome do pacote para instalação: nome do módulo para importação}
    libraries_to_install = {
        "beautifulsoup4": "bs4",
        "requests": "requests",
        "wget": "wget",
        "pandas": "pandas",
        "dask": "dask",  # Mantido por segurança, mesmo que dd e delayed não sejam usados
        "scikit-learn": "sklearn",
        "matplotlib": "matplotlib",  # Mantido por segurança, mesmo que plt não seja usado
        "tenacity": "tenacity",
        "numpy": "numpy",  # Dependência indireta de pandas e scikit-learn
        "scipy": "scipy",  # Dependência indireta de scikit-learn
    }

    # Verificar e instalar bibliotecas não padrão
    print("Iniciando processo de instalação e importação de bibliotecas!\n")
    print("Verificando e instalando bibliotecas, se necessário:\n")
    for package_name, module_name in libraries_to_install.items():
        try:
            importlib.import_module(module_name)
            print(f"{module_name} já está instalado.")
        except ImportError:
            print(f"{module_name} não encontrado. Instalando {package_name}...")
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
                print(f"{package_name} instalado com sucesso.")
            except subprocess.CalledProcessError:
                print(f"Erro ao instalar {package_name}. Verifique sua conexão ou permissões.")
                sys.exit(1)

    # Importar todas as bibliotecas e armazenar em um dicionário
    print("\nImportando bibliotecas!\n")
    try:
        from bs4 import BeautifulSoup
        import requests
        import wget
        import os
        import sys
        import zipfile
        import pandas as pd
        from urllib.parse import urljoin
        import concurrent.futures as cfutures
        import numpy as np
        import scipy
        import dask  # Mantido por segurança
        import matplotlib  # Mantido por segurança
        import shutil
        from datetime import timedelta
        from sklearn.preprocessing import StandardScaler
        from sklearn.cluster import KMeans
        from sklearn.metrics import silhouette_score
        from sklearn.metrics.pairwise import pairwise_distances
        from tenacity import retry, stop_after_attempt, wait_fixed, retry_if_exception_type

        # Definir as listas de colunas para cada dataset
        columns_empresas = [
            'CNPJ BÁSICO', 'RAZAO SOCIAL/NOME EMPRESARIAL', 'NATUREZA JURIDICA',
            'QUALIFICAÇÃO DO RESPONSÁVEL', 'CAPITAL SOCIAL DA EMPRESA', 'PORTE DA EMPRESA',
            'ENTE FEDERATIVO RESPONSÁVEL'
        ]
        columns_estabelecimentos = [
            'CNPJ BÁSICO', 'CNPJ ORDEM', 'CNPJ DV', 'IDENTIFICADOR MATRIZ/FILIAL',
            'NOME_FANTASIA', 'SITUAÇÃO CADASTRAL', 'DATA SITUAÇÃO CADASTRAL',
            'MOTIVO SITUAÇÃO CADASTRAL', 'NOME DA CIDADE NO EXTERIOR', 'PAIS',
            'DATA DE INICIO ATIVIDADE', 'CNAE FISCAL PRINCIPAL', 'CNAE FISCAL SECUNDARIA',
            'TIPO DE LOGRADOURO', 'LOGRADOURO', 'NÚMERO', 'COMPLEMENTO', 'BAIRRO',
            'CEP', 'UF', 'MUNICIPIO', 'DDD 1', 'TELEFONE 1', 'DDD 2', 'TELEFONE 2',
            'DDD DO FAX', 'FAX', 'CORREIO ELETRÔNICO', 'SITUAÇÃO ESPECIAL',
            'DATA DA SITUAÇÃO ESPECIAL'
        ]
        columns_simples = [
            'CNPJ BÁSICO', 'OPÇÃO PELO SIMPLES', 'DATA DE OPÇÃO PELO SIMPLES',
            'DATA DE EXCLUSÃO DO SIMPLES', 'OPÇÃO PELO MEI', 'DATA DE OPÇÃO PELO MEI',
            'DATA DE EXCLUSÃO DO MEI'
        ]
        columns_socios = [
            'CNPJ BÁSICO', 'IDENTIFICADOR DE SÓCIO', 'NOME DO SÓCIO (NO CASO PF) OU RAZÃO SOCIAL (NO CASO PJ)',
            'CNPJ/CPF DO SÓCIO', 'QUALIFICAÇÃO DO SÓCIO', 'DATA DE ENTRADA SOCIEDADE',
            'PAIS', 'REPRESENTANTE LEGAL', 'NOME DO REPRESENTANTE',
            'QUALIFICAÇÃO DO REPRESENTANTE LEGAL', 'FAIXA ETÁRIA'
        ]
        columns_paises = ['CÓDIGO', 'PAISES']
        columns_municipios = ['CÓDIGO', 'MUNICIPIOS']
        columns_qualificacoes = ['CÓDIGO', 'QUALIFICACOES']
        columns_naturezas = ['CÓDIGO', 'NATUREZAS JURIDICAS']
        columns_cnaes = ['CÓDIGO', 'CNAES']
        columns_motivos = ['CÓDIGO', 'MOTIVOS']

        # Definir cnaes desejados
        cnaes_desejados = ['5250803', '5231102', '5250804']

        # Dicionário com as bibliotecas e listas de colunas
        libraries = {
            "BeautifulSoup": BeautifulSoup,
            "requests": requests,
            "wget": wget,
            "os": os,
            "sys": sys,
            "zipfile": zipfile,
            "pd": pd,
            "urljoin": urljoin,
            "cfutures": cfutures,
            "np": np,
            "scipy": scipy,
            "shutil": shutil,
            "timedelta": timedelta,
            "StandardScaler": StandardScaler,
            "KMeans": KMeans,
            "silhouette_score": silhouette_score,
            "pairwise_distances": pairwise_distances,
            "retry": retry,
            "stop_after_attempt": stop_after_attempt,
            "wait_fixed": wait_fixed,
            "retry_if_exception_type": retry_if_exception_type,
            "columns_empresas": columns_empresas,
            "columns_estabelecimentos": columns_estabelecimentos,
            "columns_simples": columns_simples,
            "columns_socios": columns_socios,
            "columns_paises": columns_paises,
            "columns_municipios": columns_municipios,
            "columns_qualificacoes": columns_qualificacoes,
            "columns_naturezas": columns_naturezas,
            "columns_cnaes": columns_cnaes,
            "columns_motivos": columns_motivos,
            "cnaes_desejados": cnaes_desejados
        }
        print("Todas as bibliotecas e colunas foram configuradas com sucesso!\n")
        return libraries
    except ImportError as e:
        print(f"\nErro ao importar bibliotecas: {e}\n")
        sys.exit(1)

if __name__ == "__main__":

    libraries = setup_libraries()