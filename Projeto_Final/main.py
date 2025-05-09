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
        "lxml": "lxml"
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
        import lxml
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

def preparar_pasta(libraries):
    """
    Cria as pastas necessárias para o pipeline e retorna as variáveis de configuração.
    
    Args:
        libraries (dict): Dicionário com as bibliotecas importadas.
    
    Returns:
        tuple: (url_dados_abertos, pasta_zip, pasta_extracao, pasta_filtrados)
    """
    # Acessar as bibliotecas do dicionário
    os = libraries["os"]

    # Mensagem de log com timestamp
    print('Início do processo de criação e preparação da pasta:\n')

    # URL base dos dados abertos da Receita Federal
    url_dados_abertos = 'https://arquivos.receitafederal.gov.br/cnpj/dados_abertos_cnpj/'
    # Pasta onde os ZIPs serão baixados
    pasta_zip = r"dados-publicos-zip"
    pasta_extracao = r"dados-extraidos-csv"
    pasta_filtrados = r"dados-filtrados-csv"
    pasta_tratados = r'dados-tratados-csv'
    pasta_tabelas_finais = r'dados-finais-csv'
    # Criar a pasta se não existir e limpar arquivos existentes
    if not os.path.isdir(pasta_zip):
        os.mkdir(pasta_zip)
        print(f"Pasta criada: {pasta_zip}")
    
    if not os.path.isdir(pasta_extracao):
        os.mkdir(pasta_extracao)
        print(f"Pasta criada: {pasta_extracao}")

    if not os.path.isdir(pasta_filtrados):
        os.mkdir(pasta_filtrados)
        print(f"Pasta criada: {pasta_filtrados}")
    
    if not os.path.isdir(pasta_tratados):
        os.mkdir(pasta_tratados)
        print(f"Pasta criada: {pasta_tratados}")

    if not os.path.isdir(pasta_tabelas_finais):
        os.mkdir(pasta_tabelas_finais)
        print(f"Pasta criada: {pasta_tabelas_finais}")

    print("\nPastas criadas com sucesso!\n")

    # Retornar as variáveis para uso em outras funções
    return url_dados_abertos, pasta_zip, pasta_extracao, pasta_filtrados, pasta_tratados, pasta_tabelas_finais

def download_zip_files(libraries, url_dados_abertos, pasta_zip, max_workers=8):
    """
    Baixa os arquivos ZIP da Receita Federal para a pasta especificada.
    
    Args:
        libraries (dict): Dicionário com as bibliotecas importadas.
        url_dados_abertos (str): URL base dos dados abertos da Receita Federal.
        pasta_zip (str): Pasta onde os arquivos ZIP serão baixados.
        max_workers (int): Número máximo de threads para downloads simultâneos (padrão: 8).
    
    Returns:
        list: Lista de caminhos locais dos arquivos ZIP baixados.
    """
    print('Início do downloads dos arquivos!\n')

    # Acessar as bibliotecas do dicionário
    requests = libraries["requests"]
    BeautifulSoup = libraries["BeautifulSoup"]
    urljoin = libraries["urljoin"]
    cfutures = libraries["cfutures"]
    os = libraries["os"]
    retry = libraries["retry"]
    stop_after_attempt = libraries["stop_after_attempt"]
    wait_fixed = libraries["wait_fixed"]
    retry_if_exception_type = libraries["retry_if_exception_type"]

    # Função para baixar um único arquivo ZIP usando requests com streaming
    @retry(
        stop=stop_after_attempt(3),  # Tentar 3 vezes
        wait=wait_fixed(5),  # Esperar 5 segundos entre tentativas
        retry=retry_if_exception_type(requests.exceptions.RequestException)
    )
    def download_single_zip(zip_url):
        """Faz o download de um único arquivo ZIP e retorna o caminho local."""
        try:
            # Extrair o nome do arquivo da URL
            file_name = zip_url.split('/')[-1]
            local_path = os.path.join(pasta_zip, file_name)

            # Fazer o download com streaming
            with requests.get(zip_url, stream=True, timeout=60) as response:
                response.raise_for_status()
                with open(local_path, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=10000):
                        if chunk:  # Ignorar chunks vazios
                            f.write(chunk)
            print(f"Concluído: {zip_url}")
            return local_path
        except requests.RequestException as e:
            print(f"Erro ao baixar {zip_url}: {e}")
            raise  # Re-raise para o retry
        except Exception as e:
            print(f"Erro inesperado ao baixar {zip_url}: {e}")
            return None

    # Obtém o conteúdo da página base
    try:
        res = requests.get(url_dados_abertos, timeout=60)
        res.raise_for_status()
    except requests.RequestException as e:
        print(f"Erro ao acessar {url_dados_abertos}: {e}\n")
        raise

    soup_page = BeautifulSoup(res.text, features="lxml")

    # Considera que os links que iniciam com "20" representam os diretórios por ano/mês
    diretorios = [link.get('href') for link in soup_page.find_all('a') 
                  if link.get('href') and link.get('href').startswith('20')]
    if not diretorios:
        raise ValueError("Nenhum diretório de ano/mês encontrado.")

    # Seleciona a última referência (assumindo que a ordenação lexicográfica funcione)
    ultima_referencia = sorted(diretorios)[-1]

    # Monta a URL para o último mês disponível
    url_referencia = urljoin(url_dados_abertos, ultima_referencia)
    print(f'Pasta do último mês encontrada: {url_referencia}\n')

    # Faz o parsing da página do último mês para obter os ZIPs
    try:
        res_referencia = requests.get(url_referencia, timeout=60)
        res_referencia.raise_for_status()
    except requests.RequestException as e:
        print(f"Erro ao acessar {url_referencia}: {e}\n")
        raise

    soup_referencia = BeautifulSoup(res_referencia.text, features="lxml")

    zip_urls = []
    for link in soup_referencia.find_all('a'):
        href = link.get('href')
        if href and href.lower().endswith('.zip'):
            zip_url = urljoin(url_referencia, href)
            zip_urls.append(zip_url)

    if not zip_urls:
        raise ValueError("Nenhum arquivo ZIP encontrado na pasta do último mês.")

    # Faz o download dos arquivos ZIP usando threads
    print(f"Total de arquivos ZIP a baixar: {len(zip_urls)}")
    with cfutures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        local_paths = list(executor.map(download_single_zip, zip_urls))

    # Filtrar possíveis falhas (None) e verificar se pelo menos um arquivo foi baixado
    local_paths = [path for path in local_paths if path is not None]
    if not local_paths:
        raise RuntimeError("Nenhum arquivo ZIP foi baixado com sucesso.")

    print('\nDownload dos arquivos ZIP concluído.\n')
    return local_paths

def extrair_e_renomear_csv(libraries, pasta_zip, pasta_extracao):
    """
    Extrai os arquivos de cada ZIP, renomeia com base no nome do ZIP, adiciona .csv,
    adiciona a linha de cabeçalho com os nomes das colunas diretamente no arquivo e exclui a pasta de ZIPs.
    
    Args:
        libraries (dict): Dicionário com as bibliotecas importadas e listas de colunas.
        pasta_zip (str): Diretório onde os arquivos ZIP estão localizados.
        pasta_extracao (str): Diretório onde os arquivos serão extraídos e renomeados.
    
    Returns:
        list: Lista de caminhos dos arquivos CSV extraídos e renomeados.
    """
    # Acessar as bibliotecas do dicionário
    os = libraries["os"]
    zipfile = libraries["zipfile"]
    shutil = libraries["shutil"]

    print('Início da extração dos arquivos:\n')

    # Acessar as listas de colunas do dicionário libraries
    columns_empresas = libraries["columns_empresas"]
    columns_estabelecimentos = libraries["columns_estabelecimentos"]
    columns_simples = libraries["columns_simples"]
    columns_socios = libraries["columns_socios"]
    columns_paises = libraries["columns_paises"]
    columns_municipios = libraries["columns_municipios"]
    columns_qualificacoes = libraries["columns_qualificacoes"]
    columns_naturezas = libraries["columns_naturezas"]
    columns_cnaes = libraries["columns_cnaes"]
    columns_motivos = libraries["columns_motivos"]

    # Dicionário para mapear tipos de arquivo às suas colunas, com nomes ajustados
    column_mapping = {
        "EMPRESAS": columns_empresas,
        "ESTABELECIMENTOS": columns_estabelecimentos,
        "SIMPLES": columns_simples,
        "SOCIOS": columns_socios,
        "PAISES": columns_paises,
        "MUNICIPIOS": columns_municipios,
        "QUALIFICACOES": columns_qualificacoes,
        "NATUREZAS": columns_naturezas,
        "CNAES": columns_cnaes,
        "MOTIVOS": columns_motivos
    }

    extracted_files = []
    sucesso = True  # Flag para verificar se o processamento foi bem-sucedido

    for zip_file in os.listdir(pasta_zip):
        if zip_file.endswith('.zip'):
            zip_path = os.path.join(pasta_zip, zip_file)
            try:
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    arquivos_no_zip = zip_ref.namelist()
                    if len(arquivos_no_zip) != 1:
                        print(f"Aviso: Esperado 1 arquivo no ZIP {zip_file}, encontrado {len(arquivos_no_zip)}\n")
                        sucesso = False
                        continue
                    arquivo_dados = arquivos_no_zip[0]

                    # Extrair o arquivo
                    zip_ref.extract(arquivo_dados, pasta_extracao)
                    
                    # Renomear o arquivo extraído
                    nome_base = os.path.splitext(zip_file)[0]
                    novo_nome = f"{nome_base}.csv"
                    caminho_original = os.path.join(pasta_extracao, arquivo_dados)
                    caminho_novo = os.path.join(pasta_extracao, novo_nome)
                    shutil.move(caminho_original, caminho_novo)
                    
                    # Determinar as colunas com base no nome do arquivo ZIP
                    columns_to_use = None
                    nome_base_upper = nome_base.upper()
                    for key, columns in column_mapping.items():
                        if key in nome_base_upper:
                            columns_to_use = columns
                            break
                    
                    if columns_to_use is None:
                        print(f"Aviso: Não foi possível determinar as colunas para {zip_file}. Pulando nomeação de colunas.\n")
                        extracted_files.append(caminho_novo)
                        sucesso = False
                        continue

                    # Adicionar a linha de cabeçalho com os nomes das colunas
                    try:
                        # Ler o conteúdo existente do arquivo
                        with open(caminho_novo, 'r', encoding='latin1') as f:
                            content = f.read()
                        
                        # Criar a linha de cabeçalho com o delimitador ;
                        header = ';'.join(columns_to_use) + '\n'
                        
                        # Escrever o cabeçalho seguido do conteúdo original
                        with open(caminho_novo, 'w', encoding='latin1') as f:
                            f.write(header)
                            f.write(content)
                        
                        print(f"Extraído, renomeado e colunas nomeadas: {novo_nome}")
                    except Exception as e:
                        print(f"Erro ao adicionar cabeçalho em {novo_nome}: {e}")
                        sucesso = False
                        continue

                    extracted_files.append(caminho_novo)
            except Exception as e:
                print(f"Erro ao processar o ZIP {zip_file}: {e}\n")
                sucesso = False
                continue

    # Excluir a pasta_zip se todas as etapas foram bem-sucedidas
    if sucesso and os.path.exists(pasta_zip):
        try:
            shutil.rmtree(pasta_zip)
            print(f"\nPasta {pasta_zip} excluída com sucesso, pois não é mais necessária.\n")
        except Exception as e:
            print(f"\nErro ao excluir a pasta {pasta_zip}: {e}")
    elif not sucesso:
        print(f"\nA pasta {pasta_zip} não foi excluída devido a erros no processamento.\n")
    else:
        print(f"\nA pasta {pasta_zip} não existe, nada a excluir.\n")

    return extracted_files

def filtrar_estabelecimentos(libraries, pasta_extracao, pasta_filtrados, cnaes_desejados, chunk_size=10000):
    """
    Filtra Estabelecimentos por CNAEs e situação cadastral '2' (ativa), e concatena em um único CSV.
    Garante que o arquivo de saída seja sobrescrito e inclui diagnósticos detalhados.
    
    Args:
        libraries (dict): Dicionário com as bibliotecas importadas e listas de colunas.
        pasta_extracao (str): Diretório onde os arquivos CSV estão localizados.
        pasta_filtrados (str): Diretório onde o CSV filtrado será salvo.
        cnaes_desejados (list): Lista de CNAEs a serem filtrados.
        chunk_size (int): Tamanho dos chunks para leitura dos CSVs (padrão: 10000).
    
    Returns:
        pd.DataFrame: DataFrame com os dados filtrados.
    """
    # Acessar as bibliotecas e colunas do dicionário
    os = libraries["os"]
    pd = libraries["pd"]
    columns_estabelecimentos = libraries["columns_estabelecimentos"]

    print('Início do processo de filtro dos arquivos Estabelecimentos:')
    print(f'Filtro está usando o CNAES: {cnaes_desejados} e a Situação Cadastral Ativa!\n')

    # Definir o caminho do arquivo de saída na pasta_filtrados
    output_file = os.path.join(pasta_filtrados, 'Estabelecimentos_filtrados.csv')
    if os.path.exists(output_file):
        os.remove(output_file)
        print(f"Arquivo existente {output_file} removido para evitar apensamento.\n")

    arquivos_estabelecimentos = [f for f in os.listdir(pasta_extracao) if f.startswith('Estabelecimentos') and f.endswith('.csv')]
    filtered_chunks = []  # Sempre inicializar como lista vazia

    for arquivo in arquivos_estabelecimentos:
        caminho_arquivo = os.path.join(pasta_extracao, arquivo)
        print(f"Processando {arquivo}...")
        
        for chunk in pd.read_csv(caminho_arquivo, sep=';', chunksize=chunk_size, 
                               names=columns_estabelecimentos, encoding='latin1'):
            
            # Tratar os CNPJs no chunk (string sem zeros à esquerda)
            chunk['CNPJ BÁSICO'] = chunk['CNPJ BÁSICO'].astype(str).str.lstrip('0')
            
            # Converter colunas para string e limpar
            chunk['CNAE FISCAL PRINCIPAL'] = chunk['CNAE FISCAL PRINCIPAL'].astype(str).str.strip()
            chunk['CNAE FISCAL SECUNDARIA'] = chunk['CNAE FISCAL SECUNDARIA'].astype(str).str.strip()
            chunk['SITUAÇÃO CADASTRAL'] = chunk['SITUAÇÃO CADASTRAL'].astype(str).str.strip()
            
            # Máscaras para CNAEs
            mask_principal = chunk['CNAE FISCAL PRINCIPAL'].isin(cnaes_desejados)
            mask_secundaria = chunk['CNAE FISCAL SECUNDARIA'].str.split(',').apply(
                lambda x: any(cnae.strip() in cnaes_desejados for cnae in x) if isinstance(x, list) else False)
            
            # Máscara para situação cadastral
            mask_situacao = chunk['SITUAÇÃO CADASTRAL'].isin(['2', '02'])  # Aceita '2' e '02'
            
            # Filtrar combinando as condições
            filtered_chunk = chunk[(mask_principal | mask_secundaria) & mask_situacao]
            
            if not filtered_chunk.empty:
                # Remover colunas que são completamente NA no chunk filtrado
                filtered_chunk = filtered_chunk.dropna(axis=1, how='all')                
                filtered_chunks.append(filtered_chunk)
     
    # Concatenar os chunks filtrados, excluindo os vazios ou com apenas NA
    if filtered_chunks:
        # Filtrar chunks que não estão vazios e que não contêm apenas NA
        filtered_chunks = [chunk for chunk in filtered_chunks if not chunk.empty and not chunk.isna().all().all()]
        
        if filtered_chunks:  # Verificar novamente após a filtragem
            df_estabelecimentos_filtrados = pd.concat(filtered_chunks, ignore_index=True)
            
            # Tratar os CNPJs no DataFrame final (string sem zeros à esquerda)
            df_estabelecimentos_filtrados['CNPJ BÁSICO'] = df_estabelecimentos_filtrados['CNPJ BÁSICO'].astype(str).str.lstrip('0')
            
            # Resumo
            print(f"\nTotal de CNPJs únicos após filtro final: {len(df_estabelecimentos_filtrados['CNPJ BÁSICO'].unique())}")
            print(f"Tamanho final do DataFrame: {len(df_estabelecimentos_filtrados)}")
            
            # Salvar o resultado na pasta_filtrados, garantindo sobrescrita
            df_estabelecimentos_filtrados.to_csv(output_file, index=False, sep=';', encoding='latin1')
            print(f"\nCriado: {output_file}\n")
        else:
            print("\nNenhum dado filtrado após remover chunks vazios ou com apenas NA. Verifique os filtros de CNAEs ou SITUAÇÃO CADASTRAL.\n")
            df_estabelecimentos_filtrados = pd.DataFrame()
    else:
        print("\nNenhum dado filtrado. Verifique os filtros de CNAEs ou SITUAÇÃO CADASTRAL.\n")
        df_estabelecimentos_filtrados = pd.DataFrame()
    
    return df_estabelecimentos_filtrados

def processar_arquivos_dominio(libraries, pasta_extracao, pasta_filtrados):
    """
    Processa os arquivos de domínio (Qualificacoes, Motivos, Naturezas, Cnaes, Municipios, Paises),
    salva-os como CSVs na pasta_filtrados e retorna os DataFrames individuais.
    
    Args:
        libraries (dict): Dicionário com as bibliotecas importadas e listas de colunas.
        pasta_extracao (str): Diretório onde os arquivos CSV extraídos estão localizados.
        pasta_filtrados (str): Diretório onde os CSVs processados serão salvos.
    
    Returns:
        tuple: (df_qualificacoes, df_motivos, df_naturezas, df_cnaes, df_municipios, df_paises)
    """
    # Acessar as bibliotecas do dicionário
    os = libraries["os"]
    pd = libraries["pd"]

    print('Início do processamento de arquivos auxiliares como:')
    print('CNAES, Natureza Júridica, Países, Municipios, Qualificações dos Socios e Motivos!')

    # Acessar as listas de colunas do dicionário libraries
    columns_qualificacoes = libraries["columns_qualificacoes"]
    columns_motivos = libraries["columns_motivos"]
    columns_naturezas = libraries["columns_naturezas"]
    columns_cnaes = libraries["columns_cnaes"]
    columns_municipios = libraries["columns_municipios"]
    columns_paises = libraries["columns_paises"]

    # Dicionário para mapear nomes dos arquivos de domínio às suas colunas
    arquivos_dominio = {
        'Qualificacoes': columns_qualificacoes,
        'Motivos': columns_motivos,
        'Naturezas': columns_naturezas,
        'Cnaes': columns_cnaes,
        'Municipios': columns_municipios,
        'Paises': columns_paises
    }

    # Inicializar os DataFrames como None
    df_qualificacoes = None
    df_motivos = None
    df_naturezas = None
    df_cnaes = None
    df_municipios = None
    df_paises = None

    # Processar cada arquivo de domínio
    for nome, colunas in arquivos_dominio.items():
        arquivo = f"{nome}.csv"
        caminho_arquivo = os.path.join(pasta_extracao, arquivo)
        caminho_saida = os.path.join(pasta_filtrados, arquivo)

        if os.path.exists(caminho_arquivo):
            try:
                # Carregar o arquivo como DataFrame
                df = pd.read_csv(caminho_arquivo, sep=';', encoding='latin1')
                
                print(f"\nArquivo: {arquivo}")
                
                # Resumo
                print(f"Total de linhas: {len(df)}")
                
                # Salvar o DataFrame na pasta_filtrados
                df.to_csv(caminho_saida, index=False, sep=';', encoding='latin1')
                print(f"Salvo: {caminho_saida}")

                # Atribuir o DataFrame à variável correspondente
                if nome == 'Qualificacoes':
                    df_qualificacoes = df
                elif nome == 'Motivos':
                    df_motivos = df
                elif nome == 'Naturezas':
                    df_naturezas = df
                elif nome == 'Cnaes':
                    df_cnaes = df
                elif nome == 'Municipios':
                    df_municipios = df
                elif nome == 'Paises':
                    df_paises = df

            except Exception as e:
                print(f"\nErro ao processar {arquivo}: {e}\n")
        else:
            print(f"\nArquivo {arquivo} não encontrado em {pasta_extracao}.\n")

    return df_qualificacoes, df_motivos, df_naturezas, df_cnaes, df_municipios, df_paises

def filtrar_e_concatenar_arquivos(libraries, pasta_extracao, pasta_filtrados, df_estabelecimentos_filtrados, tipos_arquivo, columns_list, chunk_size=10000):
    """
    Filtra e concatena arquivos (ex.: Empresas, Sócios, Simples) com base no CNPJ básico presente em df_estabelecimentos_filtrados.
    Salva os arquivos filtrados na pasta_filtrados, retorna os DataFrames correspondentes e exclui a pasta_extracao no final.
    
    Args:
        libraries (dict): Dicionário com as bibliotecas importadas e listas de colunas.
        pasta_extracao (str): Diretório onde os arquivos CSV extraídos estão localizados.
        pasta_filtrados (str): Diretório onde os CSVs filtrados serão salvos.
        df_estabelecimentos_filtrados (pd.DataFrame): DataFrame com os estabelecimentos filtrados.
        tipos_arquivo (list): Lista de tipos de arquivo a processar (ex.: ['Empresas', 'Socios', 'Simples']).
        columns_list (list): Lista de listas de colunas correspondentes a cada tipo de arquivo.
        chunk_size (int): Tamanho dos chunks para leitura dos CSVs (padrão: 10000).
    
    Returns:
        tuple: Tuple de DataFrames filtrados correspondentes aos tipos de arquivo.
    """
    # Acessar as bibliotecas do dicionário
    os = libraries["os"]
    pd = libraries["pd"]
    shutil = libraries["shutil"]

    print('\nInício do filtro dos arquivos: Empresas, Sócios e Simples')
    print('Filtro está usando os cnpj restantes dos arquivos filtrados dos Estabelecimentos!\n')

    # Obter os CNPJs básicos únicos do DataFrame de estabelecimentos filtrados
    cnpj_basicos = set(df_estabelecimentos_filtrados['CNPJ BÁSICO'].astype(str).str.lstrip('0'))
    print(f"Total de CNPJs básicos únicos para filtragem: {len(cnpj_basicos)}")

    # Lista para armazenar os DataFrames filtrados
    dfs_filtrados = []
    sucesso = True  # Flag para verificar se o processamento foi bem-sucedido

    # Processar cada tipo de arquivo
    for tipo_arquivo, columns in zip(tipos_arquivo, columns_list):
        print(f"\nProcessando arquivos: {tipo_arquivo}")

        # Definir o caminho do arquivo de saída
        nome_arquivo_saida = f"{tipo_arquivo}_filtrados.csv"
        output_file = os.path.join(pasta_filtrados, nome_arquivo_saida)
        if os.path.exists(output_file):
            os.remove(output_file)
            print(f"Arquivo existente {output_file} removido para evitar apensamento.")

        # Identificar os arquivos correspondentes ao tipo
        arquivos = [f for f in os.listdir(pasta_extracao) if f.startswith(tipo_arquivo) and f.endswith('.csv')]
        filtered_chunks = []
        total_linhas_antes = 0
        total_linhas_depois = 0
        cnpjs_encontrados = set()

        # Processar cada arquivo
        for arquivo in arquivos:
            caminho_arquivo = os.path.join(pasta_extracao, arquivo)
            print(f"Processando {arquivo}...")

            try:
                for chunk in pd.read_csv(caminho_arquivo, sep=';', chunksize=chunk_size, encoding='latin1'):
                    # Contar linhas antes do filtro
                    linhas_antes = len(chunk)
                    total_linhas_antes += linhas_antes

                    # Verificar se a coluna 'CNPJ BÁSICO' existe
                    if 'CNPJ BÁSICO' not in chunk.columns:
                        print(f"Coluna 'CNPJ BÁSICO' não encontrada em {arquivo}. Pulando chunk.")
                        continue

                    # Converter CNPJs para string e remover zeros à esquerda
                    chunk['CNPJ BÁSICO'] = chunk['CNPJ BÁSICO'].astype(str).str.lstrip('0')

                    # Filtrar com base nos CNPJs básicos
                    filtered_chunk = chunk[chunk['CNPJ BÁSICO'].isin(cnpj_basicos)]

                    # Contar linhas após o filtro
                    linhas_depois = len(filtered_chunk)
                    total_linhas_depois += linhas_depois

                    # Adicionar CNPJs encontrados
                    cnpjs_encontrados.update(filtered_chunk['CNPJ BÁSICO'].dropna().unique())

                    if not filtered_chunk.empty:
                        filtered_chunks.append(filtered_chunk)

            except Exception as e:
                print(f"Erro ao processar {arquivo}: {e}")
                sucesso = False
                break

        # Concatenar os chunks filtrados, se houver
        if filtered_chunks:
            df_concatenado = pd.concat(filtered_chunks, ignore_index=True)

            # Tratar os CNPJs no DataFrame concatenado (string sem zeros à esquerda)
            df_concatenado['CNPJ BÁSICO'] = df_concatenado['CNPJ BÁSICO'].astype(str).str.lstrip('0')

            # Número de CNPJs únicos encontrados
            cnpjs_unicos = len(cnpjs_encontrados)
            print(f"Total de CNPJs básicos únicos encontrados: {cnpjs_unicos}")

            # Resumo
            print(f"Tamanho final do DataFrame: {len(df_concatenado)}")

            # Salvar o resultado na pasta_filtrados
            df_concatenado.to_csv(output_file, index=False, sep=';', encoding='latin1')
            print(f"Criado: {output_file}")

            dfs_filtrados.append(df_concatenado)
        else:
            print(f"Nenhum dado filtrado para {tipo_arquivo}. Verifique os CNPJs básicos ou os arquivos de entrada.")
            dfs_filtrados.append(pd.DataFrame())

            sucesso = False

    # Excluir a pasta_extracao se todas as etapas foram bem-sucedidas
    if sucesso and os.path.exists(pasta_extracao):
        try:
            shutil.rmtree(pasta_extracao)
            print(f"\nPasta {pasta_extracao} excluída com sucesso, pois não é mais necessária.\n")
        except Exception as e:
            print(f"\nErro ao excluir a pasta {pasta_extracao}: {e}\n")
    elif not sucesso:
        print(f"\nA pasta {pasta_extracao} não foi excluída devido a erros no processamento.\n")
    else:
        print(f"\nA pasta {pasta_extracao} não existe, nada a excluir.\n")

    return tuple(dfs_filtrados)

def tratar_estabelecimentos(df, libraries, df_cnaes, cnaes_desejados, pasta_tratados):
    """
    Realiza o tratamento básico da tabela de Estabelecimentos, incluindo formatação e limpeza.
    
    Args:
        df (pd.DataFrame): DataFrame de Estabelecimentos a ser tratado.
        libraries (dict): Dicionário com as bibliotecas importadas (pd, etc.).
        df_cnaes (pd.DataFrame): DataFrame com os CNAEs e seus nomes.
        cnaes_desejados (list): Lista de CNAEs desejados para filtragem.
    
    Returns:
        pd.DataFrame: DataFrame tratado de Estabelecimentos.
    """
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]
    os = libraries["os"]

    print(f'Início do Tratamento dos Dados: Estabelecimentos\n')

    # Verificar se o DataFrame está vazio
    if df.empty:
        print("Tabela de Estabelecimentos está vazia. Retornando DataFrame vazio.\n")
        return df

    # Fazer uma cópia do DataFrame para evitar modificações no original
    df_tratado = df.copy()

    # 1. Colunas de CNPJ: sem alterações

    # 2. Identificador Matriz/Filial
    # Mapear para 0 (Matriz) e 1 (Filial)
    mapeamento_matriz_filial = {'1': 0, '2': 1, 1: 0, 2: 1}
    df_tratado['IDENTIFICADOR MATRIZ/FILIAL'] = df_tratado['IDENTIFICADOR MATRIZ/FILIAL'].map(mapeamento_matriz_filial).astype(int)
    
    # Criar coluna MATRIZ_FILIAL para contatos
    df_tratado['MATRIZ_FILIAL'] = df_tratado['IDENTIFICADOR MATRIZ/FILIAL'].map({0: 'Matriz', 1: 'Filial'})

    # 3. Remover colunas de Situação Cadastral
    colunas_remover = ['SITUAÇÃO CADASTRAL', 'DATA SITUAÇÃO CADASTRAL', 'MOTIVO SITUAÇÃO CADASTRAL']
    df_tratado = df_tratado.drop(columns=[col for col in colunas_remover if col in df_tratado.columns])

    # 4. Tratamento de colunas de contato e endereço
    # Colunas que devem ter nulos preenchidos com "Não Informado"
    colunas_contato = [
        'NOME_FANTASIA', 'NOME DA CIDADE NO EXTERIOR', 'TIPO DE LOGRADOURO', 'LOGRADOURO',
        'NÚMERO', 'COMPLEMENTO', 'BAIRRO', 'CEP', 'UF', 'MUNICIPIO', 'DDD 1', 'TELEFONE 1',
        'DDD 2', 'TELEFONE 2', 'DDD DO FAX', 'FAX', 'CORREIO ELETRÔNICO'
    ]
    for col in colunas_contato:
        if col in df_tratado.columns:
            df_tratado[col] = df_tratado[col].fillna("Não Informado").astype(str)

    # Tratamento específico para PAIS
    if 'PAIS' in df_tratado.columns:
        # Preencher nulos com base em UF
        df_tratado['PAIS'] = df_tratado.apply(
            lambda row: "999" if pd.isna(row['PAIS']) and row['UF'] == 'EX' else 
                        "105" if pd.isna(row['PAIS']) and row['UF'] != 'EX' else 
                        row['PAIS'], 
            axis=1
        )
        # Remover .0 e zeros à esquerda
        df_tratado['PAIS'] = df_tratado['PAIS'].astype(str).str.replace(r'\.0$', '', regex=True).str.lstrip('0')
        # Se o valor for vazio após remoção, manter como "0"
        df_tratado['PAIS'] = df_tratado['PAIS'].replace('', '0')

    # Tratamento para MUNICIPIO
    if 'MUNICIPIO' in df_tratado.columns:
        df_tratado['MUNICIPIO'] = df_tratado['MUNICIPIO'].astype(str).str.replace(r'\.0$', '', regex=True).str.lstrip('0')
        df_tratado['MUNICIPIO'] = df_tratado['MUNICIPIO'].replace('', '0')

    # Remover .0 de CEP, DDD, TELEFONE, FAX
    colunas_remover_ponto_zero = ['CEP', 'DDD 1', 'DDD 2', 'DDD DO FAX', 'TELEFONE 1', 'TELEFONE 2', 'FAX']
    for col in colunas_remover_ponto_zero:
        if col in df_tratado.columns:
            df_tratado[col] = df_tratado[col].astype(str).str.replace(r'\.0$', '', regex=True)

    # 5. Data de Início de Atividade
    if 'DATA DE INICIO ATIVIDADE' in df_tratado.columns:
        # Remover .0 se presente
        df_tratado['DATA DE INICIO ATIVIDADE'] = df_tratado['DATA DE INICIO ATIVIDADE'].astype(str).str.replace(r'\.0$', '', regex=True)
        # Converter para datetime
        df_tratado['DATA DE INICIO ATIVIDADE'] = pd.to_datetime(df_tratado['DATA DE INICIO ATIVIDADE'], format='%Y%m%d', errors='coerce')
        # Criar TEMPO_EMPRESA_ANOS
        current_date = pd.to_datetime('today')
        df_tratado['TEMPO_EMPRESA_ANOS'] = (current_date - df_tratado['DATA DE INICIO ATIVIDADE']).dt.days / 365.25
        df_tratado['TEMPO_EMPRESA_ANOS'] = df_tratado['TEMPO_EMPRESA_ANOS'].round(2)

    # 6. CNAE
    # Para contatos: Cnae Primario
    if 'CNAE FISCAL PRINCIPAL' in df_tratado.columns and df_cnaes is not None:
        # Garantir que CNAE FISCAL PRINCIPAL seja string
        df_tratado['CNAE FISCAL PRINCIPAL'] = df_tratado['CNAE FISCAL PRINCIPAL'].astype(str).str.strip()
        # Verificar se o CNAE está na lista de desejados
        df_tratado['CNAE_ENCONTRADO'] = df_tratado['CNAE FISCAL PRINCIPAL'].isin(cnaes_desejados)
        # Preparar df_cnaes para o merge
        df_cnaes = df_cnaes.rename(columns={'CNAES': 'CNAE_NOME'})
        df_cnaes['CÓDIGO'] = df_cnaes['CÓDIGO'].astype(str).str.strip()
        # Fazer o merge para obter o nome do CNAE
        df_tratado = df_tratado.merge(df_cnaes[['CÓDIGO', 'CNAE_NOME']], left_on='CNAE FISCAL PRINCIPAL', right_on='CÓDIGO', how='left')
        # Criar a coluna Cnae Primario
        df_tratado['CNAE PRIMARIO'] = df_tratado.apply(
            lambda row: row['CNAE_NOME'] if row['CNAE_ENCONTRADO'] else "Não Encontrado", axis=1
        )
        # Limpar colunas temporárias
        df_tratado = df_tratado.drop(columns=['CÓDIGO', 'CNAE_NOME', 'CNAE_ENCONTRADO'])

    # Para contatos: Cnae Secundario
    if 'CNAE FISCAL SECUNDARIA' in df_tratado.columns and df_cnaes is not None:
        def get_cnaes_secundarios(row):
            if pd.isna(row['CNAE FISCAL SECUNDARIA']) or row['CNAE FISCAL SECUNDARIA'] == '':
                return "Não Encontrado"
            cnaes = row['CNAE FISCAL SECUNDARIA'].split(',')
            cnaes_encontrados = [cnae.strip() for cnae in cnaes if cnae.strip() in cnaes_desejados]
            if not cnaes_encontrados:
                return "Não Encontrado"
            # Buscar nomes no df_cnaes
            nomes = df_cnaes[df_cnaes['CÓDIGO'].isin(cnaes_encontrados)]['CNAE_NOME'].tolist()
            return " | ".join(nomes) if nomes else "Não Encontrado"

        df_tratado['CNAE SECUNDARIO'] = df_tratado.apply(get_cnaes_secundarios, axis=1)

    # Para cluster: Contagem de CNAEs Secundários
    if 'CNAE FISCAL SECUNDARIA' in df_tratado.columns:
        df_tratado['CONTAGEM_CNAES_SECUNDARIOS'] = df_tratado['CNAE FISCAL SECUNDARIA'].apply(
            lambda x: len(x.split(',')) if pd.notna(x) and x != '' else 0
        ).astype(int)

    # Para cluster: CNAE Primário Desejado
    if 'CNAE FISCAL PRINCIPAL' in df_tratado.columns:
        df_tratado['CNAE_PRIMARIO_DESEJADO'] = df_tratado['CNAE FISCAL PRINCIPAL'].isin(cnaes_desejados).astype(int)

    # Para cluster: Quantidade de CNAEs Desejados
    if 'CNAE FISCAL PRINCIPAL' in df_tratado.columns and 'CNAE FISCAL SECUNDARIA' in df_tratado.columns:
        def contar_cnaes_desejados(row):
            count = 0
            # Contar no CNAE FISCAL PRINCIPAL
            if row['CNAE FISCAL PRINCIPAL'] in cnaes_desejados:
                count += 1
            # Contar no CNAE FISCAL SECUNDARIA
            if pd.notna(row['CNAE FISCAL SECUNDARIA']) and row['CNAE FISCAL SECUNDARIA'] != '':
                cnaes = row['CNAE FISCAL SECUNDARIA'].split(',')
                count += sum(1 for cnae in cnaes if cnae.strip() in cnaes_desejados)
            return count

        df_tratado['QTD_CNAES_DESEJADOS'] = df_tratado.apply(contar_cnaes_desejados, axis=1).astype(int)

    colunas_remover = ['CNAE FISCAL PRINCIPAL', 'CNAE FISCAL SECUNDARIA']
    df_tratado = df_tratado.drop(columns=[col for col in colunas_remover if col in df_tratado.columns])

    # 7. Situação Especial
    if 'SITUAÇÃO ESPECIAL' in df_tratado.columns:
        # Criar TEM_SITUACAO_ESPECIAL para cluster
        df_tratado['TEM_SITUACAO_ESPECIAL'] = df_tratado['SITUAÇÃO ESPECIAL'].notna().astype(int)

        # Preencher nulos em SITUAÇÃO ESPECIAL com "Sem Situação Especial"
        df_tratado['SITUAÇÃO ESPECIAL'] = df_tratado['SITUAÇÃO ESPECIAL'].fillna("Sem Situação Especial")

    if 'DATA DA SITUAÇÃO ESPECIAL' in df_tratado.columns:
        # Remover .0 se presente
        df_tratado['DATA DA SITUAÇÃO ESPECIAL'] = df_tratado['DATA DA SITUAÇÃO ESPECIAL'].astype(str).str.replace(r'\.0$', '', regex=True)
        # Converter para datetime e depois para string no formato 'YYYY-MM-DD'
        df_tratado['DATA DA SITUAÇÃO ESPECIAL'] = pd.to_datetime(df_tratado['DATA DA SITUAÇÃO ESPECIAL'], format='%Y%m%d', errors='coerce').dt.strftime('%Y-%m-%d')
        # Preencher nulos com "Sem Situação Especial"
        df_tratado['DATA DA SITUAÇÃO ESPECIAL'] = df_tratado['DATA DA SITUAÇÃO ESPECIAL'].fillna("Sem Situação Especial")

    # Definir o caminho do arquivo de saída
    output_file = os.path.join(pasta_tratados, 'Estabelecimentos_tratados.csv')
    if os.path.exists(output_file):
        os.remove(output_file)
        print(f"Arquivo existente {output_file} removido para evitar apensamento.\n")

    # Salvar o DataFrame tratado como CSV
    df_tratado.to_csv(output_file, index=False, sep=';', encoding='latin1')
    print(f"Criado: {output_file}\n")

    print("Tabela de Estabelecimentos tratada com sucesso.\n")
    return df_tratado

def tratar_socios(df, libraries, pasta_tratados):
    """
    Realiza o tratamento da tabela de Sócios, incluindo transformações e agregações por CNPJ.
    
    Args:
        df (pd.DataFrame): DataFrame de Sócios a ser tratado.
        libraries (dict): Dicionário com as bibliotecas importadas (pd, etc.).
    
    Returns:
        pd.DataFrame: DataFrame tratado e agregado por CNPJ BÁSICO.
    """
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]
    timedelta = libraries["timedelta"]
    os = libraries["os"]

    # Fazer uma cópia do DataFrame para evitar modificações no original
    df_tratado = df.copy()

    print(f'Início do Tratamento e Agrupamento dos Dados: Socios\n')

    # Verificar se o DataFrame está vazio
    if df_tratado.empty:
        print("Tabela de Sócios está vazia. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['CNPJ BÁSICO', 'ANTIGUIDADE_SOCIO_MAIS_ANTIGO', 'CONTAGEM_GESTAO', 
                                    'CONTAGEM_SOCIOS_COMUNS', 'CONTAGEM_SOCIOS_ESPECIAIS', 'CONTAGEM_OUTROS',
                                    'CONTAGEM_JOVENS', 'CONTAGEM_MEIA_IDADE', 'CONTAGEM_IDOSOS', 
                                    'CONTAGEM_NAO_INFORMADO', 'NUM_SOCIOS', 'NUM_SOCIOS_PF', 'NUM_SOCIOS_PJ',
                                    'NUM_SOCIOS_ESTRANGEIRO', 'TEM_REPRESENTANTE_LEGAL'])

    # Log do número de CNPJs únicos antes do tratamento
    print(f"Total de CNPJs únicos em df_socios antes do tratamento: {len(df_tratado['CNPJ BÁSICO'].unique())}")
    
    # Garantir que CNPJ BÁSICO está no formato correto
    df_tratado['CNPJ BÁSICO'] = df_tratado['CNPJ BÁSICO'].astype(str).str.lstrip('0')

    # 1. Transformar DATA DE ENTRADA SOCIEDADE para datetime e calcular antiguidade
    if 'DATA DE ENTRADA SOCIEDADE' in df_tratado.columns:
        df_tratado['DATA DE ENTRADA SOCIEDADE'] = df_tratado['DATA DE ENTRADA SOCIEDADE'].astype(str).str.replace('.0', '', regex=False)
        df_tratado['DATA DE ENTRADA SOCIEDADE'] = pd.to_datetime(df_tratado['DATA DE ENTRADA SOCIEDADE'], format='%Y%m%d', errors='coerce')
        df_tratado['ANTIGUIDADE_SOCIO'] = (pd.to_datetime('today') - df_tratado['DATA DE ENTRADA SOCIEDADE']) / timedelta(days=365.25)
        df_tratado['ANTIGUIDADE_SOCIO'] = df_tratado['ANTIGUIDADE_SOCIO'].round(2)

    # 2. Definir grupos de qualificações (atualizados com base na tabela fornecida)
    qualificacoes_gestao = [5, 10, 16, 8, 49, 17, 33, 73, 74]  # Adicionados: Procurador, Tesoureiro, Presidente Exterior, Sócio-Administrador Exterior
    qualificacoes_socios_comuns = [22, 23, 24, 25, 28, 47, 48, 52, 53]  # Adicionados: Sócio PF/PJ Brasil, Sócio com/sem Capital
    qualificacoes_socios_especiais = [30, 29, 37, 38, 65, 56, 57, 58, 66, 67, 68, 69, 79]  # Adicionados: Sócios Comanditários Exterior/Incapaz, Titulares Exterior/Incapaz/Menor, Beneficiário Final, Titular PJ Exterior

    df_tratado['QUAL_GESTAO'] = df_tratado['QUALIFICAÇÃO DO SÓCIO'].isin(qualificacoes_gestao).astype(int)
    df_tratado['QUAL_SOCIOS_COMUNS'] = df_tratado['QUALIFICAÇÃO DO SÓCIO'].isin(qualificacoes_socios_comuns).astype(int)
    df_tratado['QUAL_SOCIOS_ESPECIAIS'] = df_tratado['QUALIFICAÇÃO DO SÓCIO'].isin(qualificacoes_socios_especiais).astype(int)
    df_tratado['QUAL_OUTROS'] = (~df_tratado['QUALIFICAÇÃO DO SÓCIO'].isin(qualificacoes_gestao + qualificacoes_socios_comuns + qualificacoes_socios_especiais)).astype(int)

    # 3. Definir grupos de faixas etárias
    df_tratado['FAIXA_JOVENS'] = df_tratado['FAIXA ETÁRIA'].between(1, 3).astype(int)
    df_tratado['FAIXA_MEIA_IDADE'] = df_tratado['FAIXA ETÁRIA'].between(4, 6).astype(int)
    df_tratado['FAIXA_IDOSOS'] = df_tratado['FAIXA ETÁRIA'].between(7, 9).astype(int)
    df_tratado['FAIXA_NAO_INFORMADO'] = (df_tratado['FAIXA ETÁRIA'] == 0).astype(int)

    # 4. Criar colunas para tipos de sócios
    df_tratado['SOCIO_PF'] = (df_tratado['IDENTIFICADOR DE SÓCIO'] == 2).astype(int)
    df_tratado['SOCIO_PJ'] = (df_tratado['IDENTIFICADOR DE SÓCIO'] == 1).astype(int)
    df_tratado['SOCIO_ESTRANGEIRO'] = (df_tratado['IDENTIFICADOR DE SÓCIO'] == 3).astype(int)

    # 5. Criar coluna binária para Representante Legal
    if 'QUALIFICAÇÃO DO REPRESENTANTE LEGAL' in df_tratado.columns:
        df_tratado['TEM_REPRESENTANTE_LEGAL'] = (df_tratado['QUALIFICAÇÃO DO REPRESENTANTE LEGAL'].notna() & (df_tratado['QUALIFICAÇÃO DO REPRESENTANTE LEGAL'] != 0)).astype(int)

    # 6. Agregar por CNPJ BÁSICO
    agg_dict = {
        'ANTIGUIDADE_SOCIO': 'min',
        'QUAL_GESTAO': 'sum',
        'QUAL_SOCIOS_COMUNS': 'sum',
        'QUAL_SOCIOS_ESPECIAIS': 'sum',
        'QUAL_OUTROS': 'sum',
        'FAIXA_JOVENS': 'sum',
        'FAIXA_MEIA_IDADE': 'sum',
        'FAIXA_IDOSOS': 'sum',
        'FAIXA_NAO_INFORMADO': 'sum',
        'SOCIO_PF': 'sum',
        'SOCIO_PJ': 'sum',
        'SOCIO_ESTRANGEIRO': 'sum',
        'TEM_REPRESENTANTE_LEGAL': 'max'
    }

    df_agg = df_tratado.groupby('CNPJ BÁSICO').agg(agg_dict).reset_index()
    df_agg = df_agg.rename(columns={
        'ANTIGUIDADE_SOCIO': 'SOCIO_MAIS_ANTIGO',
        'QUAL_GESTAO': 'CONTAGEM_GESTAO',
        'QUAL_SOCIOS_COMUNS': 'CONTAGEM_SOCIOS_COMUNS',
        'QUAL_SOCIOS_ESPECIAIS': 'CONTAGEM_SOCIOS_ESPECIAIS',
        'QUAL_OUTROS': 'CONTAGEM_OUTROS',
        'FAIXA_JOVENS': 'CONTAGEM_JOVENS',
        'FAIXA_MEIA_IDADE': 'CONTAGEM_MEIA_IDADE',
        'FAIXA_IDOSOS': 'CONTAGEM_IDOSOS',
        'FAIXA_NAO_INFORMADO': 'CONTAGEM_NAO_INFORMADO',
        'SOCIO_PF': 'NUM_SOCIOS_PF',
        'SOCIO_PJ': 'NUM_SOCIOS_PJ',
        'SOCIO_ESTRANGEIRO': 'NUM_SOCIOS_ESTRANGEIRO',
        'TEM_REPRESENTANTE_LEGAL': 'TEM_REPRESENTANTE_LEGAL'
    })

    # Calcular NUM_SOCIOS
    df_agg['NUM_SOCIOS'] = df_agg['NUM_SOCIOS_PF'] + df_agg['NUM_SOCIOS_PJ'] + df_agg['NUM_SOCIOS_ESTRANGEIRO']

    # Log do número de CNPJs únicos após o tratamento
    print(f"Total de CNPJs únicos em df_socios após o tratamento: {len(df_agg['CNPJ BÁSICO'].unique())}\n")

    # Definir o caminho do arquivo de saída
    output_file = os.path.join(pasta_tratados, 'Socios_tratados.csv')
    if os.path.exists(output_file):
        os.remove(output_file)
        print(f"Arquivo existente {output_file} removido para evitar apensamento.\n")

    # Salvar o DataFrame tratado como CSV
    df_agg.to_csv(output_file, index=False, sep=';', encoding='latin1')
    print(f"Criado: {output_file}\n")

    print("Tabela de Sócios tratada e agregada com sucesso.\n")
    return df_agg

def tratar_empresas(df, libraries, pasta_tratados):
    """
    Realiza o tratamento do DataFrame de empresas filtradas.
    
    Args:
        df (pd.DataFrame): DataFrame de empresas a ser tratado.
        libraries (dict): Dicionário com as bibliotecas importadas (pd, os, etc.).
    
    Returns:
        pd.DataFrame: DataFrame tratado.
    """
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]
    os = libraries["os"]

    print(f'Início do Tratamento dos Dados: Empresas\n')
    
    # Verificar se o DataFrame está vazio
    if df.empty:
        print("O DataFrame está vazio. Retornando como está.\n")
        return df
    
    # Fazer uma cópia do DataFrame
    df_tratado = df.copy()
    
    # Log do número de CNPJs únicos antes do tratamento
    print(f"Total de CNPJs únicos em df_empresas antes do tratamento: {len(df_tratado['CNPJ BÁSICO'].unique())}")
    
    # 1. Remover colunas desnecessárias
    colunas_remover = ['NATUREZA JURIDICA', 'QUALIFICAÇÃO DO RESPONSÁVEL', 'ENTE FEDERATIVO RESPONSÁVEL']
    df_tratado = df_tratado.drop(columns=[col for col in colunas_remover if col in df_tratado.columns])
    
    # 2. Tratar CAPITAL SOCIAL DA EMPRESA
    df_tratado['CAPITAL SOCIAL DA EMPRESA'] = df_tratado['CAPITAL SOCIAL DA EMPRESA'].astype(str).str.replace(',', '.')
    df_tratado['CAPITAL SOCIAL DA EMPRESA'] = pd.to_numeric(df_tratado['CAPITAL SOCIAL DA EMPRESA'], errors='coerce').astype(float)

    # 3. Caso houver valores nulos em Razao Social/Nome Empresarial
    df_tratado['RAZAO SOCIAL/NOME EMPRESARIAL'] = df_tratado['RAZAO SOCIAL/NOME EMPRESARIAL'].fillna("Não Informado").astype(str)
    
    # Log do número de CNPJs únicos após o tratamento
    print(f"Total de CNPJs únicos em df_empresas após o tratamento: {len(df_tratado['CNPJ BÁSICO'].unique())}\n")

    # Definir o caminho do arquivo de saída
    output_file = os.path.join(pasta_tratados, 'Empresas_tratadas.csv')
    if os.path.exists(output_file):
        os.remove(output_file)
        print(f"Arquivo existente {output_file} removido para evitar apensamento.\n")

    # Salvar o DataFrame tratado como CSV
    df_tratado.to_csv(output_file, index=False, sep=';', encoding='latin1')
    print(f"Criado: {output_file}\n")
    
    print("DataFrame de empresas tratado com sucesso!\n")
    return df_tratado

def tratar_simples(df, libraries, pasta_tratados):
    """
    Realiza o tratamento do DataFrame de Simples filtrado.
    
    Args:
        df (pd.DataFrame): DataFrame de Simples a ser tratado.
        libraries (dict): Dicionário com as bibliotecas importadas (pd, os, etc.).
    
    Returns:
        pd.DataFrame: DataFrame tratado.
    """
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]
    os = libraries["os"]
 
    print(f'Início do Tratamento dos Dados: Simples\n')
       
    # Verificar se o DataFrame está vazio
    if df.empty:
        print("O DataFrame está vazio. Retornando como está.\n")
        return df
    
    # Fazer uma cópia do DataFrame
    df_tratado = df.copy()
    
    # Log do número de CNPJs únicos antes do tratamento
    print(f"Total de CNPJs únicos em df_simples antes do tratamento: {len(df_tratado['CNPJ BÁSICO'].unique())}")
    
    # 1. Preencher valores nulos (se houver)
    df_tratado['OPÇÃO PELO SIMPLES'] = df_tratado['OPÇÃO PELO SIMPLES'].fillna("OUTROS").astype(str)
    df_tratado['OPÇÃO PELO MEI'] = df_tratado['OPÇÃO PELO MEI'].fillna("OUTROS").astype(str)
    
    # 2. Criar coluna binária PARTICIPA_SIMPLES
    df_tratado['PARTICIPA_SIMPLES_MEI'] = (
        (df_tratado['OPÇÃO PELO SIMPLES'] == 'S') & 
        (df_tratado['OPÇÃO PELO MEI'].isin(['S', 'N']))
    ).astype(int)

    # 3. Criar coluna TEM_SIMPLES_MEI para a tabela de contatos
    df_tratado['TEM_SIMPLES_MEI'] = df_tratado['PARTICIPA_SIMPLES_MEI'].map({1: 'Sim', 0: 'Não'})

    # 4. Remover colunas de datas
    colunas_remover = [
        'DATA DE OPÇÃO PELO SIMPLES', 'DATA DE EXCLUSÃO DO SIMPLES',
        'DATA DE OPÇÃO PELO MEI', 'DATA DE EXCLUSÃO DO MEI',
        'OPÇÃO PELO MEI', 'OPÇÃO PELO SIMPLES'
    ]
    df_tratado = df_tratado.drop(columns=[col for col in colunas_remover if col in df_tratado.columns])
    
    # Log do número de CNPJs únicos após o tratamento
    print(f"Total de CNPJs únicos em df_simples após o tratamento: {len(df_tratado['CNPJ BÁSICO'].unique())}\n")

    # Definir o caminho do arquivo de saída
    output_file = os.path.join(pasta_tratados, 'Simples_tratado.csv')
    if os.path.exists(output_file):
        os.remove(output_file)
        print(f"Arquivo existente {output_file} removido para evitar apensamento.\n")

    # Salvar o DataFrame tratado como CSV
    df_tratado.to_csv(output_file, index=False, sep=';', encoding='latin1')
    print(f"Criado: {output_file}\n")
    
    print("DataFrame de Simples tratado com sucesso!\n")
    return df_tratado

def unificar_tabelas(libraries, df_estabelecimentos, df_empresas, df_socios, df_simples):
    """
    Unifica os DataFrames tratados usando CNPJ BÁSICO como chave, com df_estabelecimentos como base.
    
    Args:
        libraries (dict): Dicionário com as bibliotecas importadas (pd, etc.).
        df_estabelecimentos (pd.DataFrame): DataFrame tratado de Estabelecimentos.
        df_empresas (pd.DataFrame): DataFrame tratado de Empresas.
        df_socios (pd.DataFrame): DataFrame tratado de Sócios.
        df_simples (pd.DataFrame): DataFrame tratado de Simples.
    
    Returns:
        pd.DataFrame: DataFrame unificado.
    """
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]

    print('Início da Unificação das Tabelas')
    print('Tabelas serão unificadas usando a de Estabelecimentos como base\n')
        
    # Verificar se o DataFrame base (Estabelecimentos) está vazio
    if df_estabelecimentos.empty:
        print("O DataFrame de Estabelecimentos está vazio. Retornando DataFrame vazio.\n")
        return pd.DataFrame()
    
    # Fazer uma cópia do DataFrame base
    df_unificado = df_estabelecimentos.copy()
    
    # Padronizar CNPJ BÁSICO em todos os DataFrames (string sem zeros à esquerda)
    df_unificado['CNPJ BÁSICO'] = df_unificado['CNPJ BÁSICO'].astype(str).str.lstrip('0')
    
    # 1. Unificar com df_empresas (left join)
    if not df_empresas.empty:
        df_empresas['CNPJ BÁSICO'] = df_empresas['CNPJ BÁSICO'].astype(str).str.lstrip('0')
        df_unificado = df_unificado.merge(
            df_empresas,
            on='CNPJ BÁSICO',
            how='left',
            suffixes=('', '_empresas')
        )
    else:
        print("DataFrame de Empresas está vazio. Pulando a unificação com Empresas.\n")
    
    # 2. Unificar com df_socios (left join)
    if not df_socios.empty:
        df_socios['CNPJ BÁSICO'] = df_socios['CNPJ BÁSICO'].astype(str).str.lstrip('0')
        df_unificado = df_unificado.merge(
            df_socios,
            on='CNPJ BÁSICO',
            how='left',
            suffixes=('', '_socios')
        )
    else:
        print("DataFrame de Sócios está vazio. Pulando a unificação com Sócios.\n")
    
    # 3. Unificar com df_simples (left join)
    if not df_simples.empty:
        df_simples['CNPJ BÁSICO'] = df_simples['CNPJ BÁSICO'].astype(str).str.lstrip('0')
        df_unificado = df_unificado.merge(
            df_simples,
            on='CNPJ BÁSICO',
            how='left',
            suffixes=('', '_simples')
        )
    else:
        print("DataFrame de Simples está vazio. Pulando a unificação com Simples.\n")
    
    print("Tabelas unificadas com sucesso!\n")
    return df_unificado

def tratar_unificado(df, libraries, pasta_tratados):
    """
    Realiza o tratamento do DataFrame unificado, lidando com valores nulos e inconsistências.
    
    Args:
        df (pd.DataFrame): DataFrame unificado.
        libraries (dict): Dicionário com as bibliotecas importadas (pd, os, etc.).
    
    Returns:
        pd.DataFrame: DataFrame tratado.
    """
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]
    os = libraries["os"]

    print('Início do tratamento da Tabela Unificada!\n')

    # Verificar se o DataFrame está vazio
    if df.empty:
        print("O DataFrame unificado está vazio. Retornando como está.\n")
        return df
    
    # Fazer uma cópia do DataFrame
    df_tratado = df.copy()
    
    # 1. Tratar valores nulos de df_empresas_tratado
    # RAZAO SOCIAL/NOME EMPRESARIAL: Preencher com NOME_FANTASIA
    df_tratado['RAZAO SOCIAL/NOME EMPRESARIAL'] = df_tratado['RAZAO SOCIAL/NOME EMPRESARIAL'].fillna(df_tratado['NOME_FANTASIA']).astype(str)
    
    # CAPITAL SOCIAL DA EMPRESA: Preencher com 0
    df_tratado['CAPITAL SOCIAL DA EMPRESA'] = df_tratado['CAPITAL SOCIAL DA EMPRESA'].fillna(0).astype(float)
    
    # PORTE DA EMPRESA: Preencher com base em IDENTIFICADOR MATRIZ/FILIAL
    df_tratado['PORTE DA EMPRESA'] = df_tratado.apply(
        lambda row: 5 if pd.isna(row['PORTE DA EMPRESA']) and row['IDENTIFICADOR MATRIZ/FILIAL'] == 0
        else (3 if pd.isna(row['PORTE DA EMPRESA']) and row['IDENTIFICADOR MATRIZ/FILIAL'] == 1
              else row['PORTE DA EMPRESA']),
        axis=1
    )

    # Substituir vírgulas por pontos e converter para int
    df_tratado['PORTE DA EMPRESA'] = df_tratado['PORTE DA EMPRESA'].astype(str).str.replace(',', '.')
    df_tratado['PORTE DA EMPRESA'] = pd.to_numeric(df_tratado['PORTE DA EMPRESA'], errors='coerce').astype(int)
    
    # 2. Tratar valores nulos de df_socios_tratado
    # SOCIO_MAIS_ANTIGO: Preencher com TEMPO_EMPRESA_ANOS
    df_tratado['SOCIO_MAIS_ANTIGO'] = df_tratado['SOCIO_MAIS_ANTIGO'].fillna(df_tratado['TEMPO_EMPRESA_ANOS']).astype(float)
    
    # Outras colunas numéricas de sócios: Preencher com 0
    colunas_socios_numericas = [
        'CONTAGEM_GESTAO', 'CONTAGEM_SOCIOS_COMUNS', 'CONTAGEM_SOCIOS_ESPECIAIS',
        'CONTAGEM_OUTROS', 'CONTAGEM_JOVENS', 'CONTAGEM_MEIA_IDADE', 'CONTAGEM_IDOSOS',
        'CONTAGEM_NAO_INFORMADO', 'NUM_SOCIOS', 'NUM_SOCIOS_PF', 'NUM_SOCIOS_PJ',
        'NUM_SOCIOS_ESTRANGEIRO', 'TEM_REPRESENTANTE_LEGAL'
    ]
    for col in colunas_socios_numericas:
        df_tratado[col] = df_tratado[col].fillna(0).astype(int)
    
    # 3. Tratar valores nulos de df_simples_tratado
    df_tratado['PARTICIPA_SIMPLES_MEI'] = df_tratado['PARTICIPA_SIMPLES_MEI'].fillna(0).astype(int)
    df_tratado['TEM_SIMPLES_MEI'] = df_tratado['TEM_SIMPLES_MEI'].fillna('Não').astype(str)

    # 4. Excluir linhas com SITUAÇÃO ESPECIAL = 'FALIDO'
    total_linhas_antes = len(df_tratado)
    df_tratado = df_tratado[df_tratado['SITUAÇÃO ESPECIAL'] != 'FALIDO']
    total_linhas_excluidas = total_linhas_antes - len(df_tratado)
    if total_linhas_excluidas > 0:
        print(f"{total_linhas_excluidas} linhas excluídas devido a SITUAÇÃO ESPECIAL = 'FALIDO'.\n")

    # Definir o caminho do arquivo de saída
    output_file = os.path.join(pasta_tratados, 'Unificado_tratado.csv')
    if os.path.exists(output_file):
        os.remove(output_file)
        print(f"Arquivo existente {output_file} removido para evitar apensamento.\n")

    # Salvar o DataFrame tratado como CSV
    df_tratado.to_csv(output_file, index=False, sep=';', encoding='latin1')
    print(f"Criado: {output_file}\n")
    
    print("DataFrame unificado tratado com sucesso!\n")
    return df_tratado

def preparar_unificado(df, libraries, df_paises, df_municipios):
    """
    Prepara o DataFrame unificado criando colunas derivadas como CNPJ_COMPLETO, colunas de endereço e telefones formatados,
    e remove colunas antigas desnecessárias.
    
    Args:
        df (pd.DataFrame): DataFrame unificado tratado.
        libraries (dict): Dicionário com as bibliotecas importadas (pd, os, etc.).
        df_paises (pd.DataFrame): DataFrame com os dados de países (colunas: CÓDIGO, PAISES).
        df_municipios (pd.DataFrame): DataFrame com os dados de municípios (colunas: CÓDIGO, MUNICIPIOS).
    
    Returns:
        pd.DataFrame: DataFrame unificado com colunas derivadas e colunas antigas removidas.
    """
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]

    print('Início da criação e tratamento das Tabelas Cluster e Contatos!')
    print('Tabela Cluster será importante para criarmos grupos de Empresas com características semelhantes')
    print('Tabela Contatos será um resumo de informações sobre a empresa, como por exemplo:')
    print('Endereço, Localização, Telefones, E-mail, os CNAES Primarios e Secundarios, e muito mais!\n')

    # Configurar o pandas para exibir colunas sem corte (para LOGRADOURO_COMPLETO)
    pd.set_option('display.max_colwidth', None)
    
    # Verificar se o DataFrame está vazio
    if df.empty:
        print("O DataFrame unificado está vazio. Retornando como está.\n")
        return df
    
    # Fazer uma cópia do DataFrame
    df_preparado = df.copy()
    
    # Garantir que colunas numéricas sejam convertidas para string antes das concatenações
    colunas_para_string = [
        'CNPJ BÁSICO', 'CNPJ ORDEM', 'CNPJ DV',  # Para CNPJ_COMPLETO
        'TIPO DE LOGRADOURO', 'LOGRADOURO', 'NÚMERO', 'COMPLEMENTO', 'BAIRRO', 'CEP',
        'UF', 'MUNICIPIO', 'NOME DA CIDADE NO EXTERIOR', 'PAIS',  # Para colunas de endereço
        'DDD 1', 'TELEFONE 1', 'DDD 2', 'TELEFONE 2', 'DDD DO FAX', 'FAX'  # Para telefones
    ]
    for col in colunas_para_string:
        if col in df_preparado.columns:
            df_preparado[col] = df_preparado[col].astype(str)
    
    # 1. Criar CNPJ_COMPLETO
    df_preparado['CNPJ_COMPLETO'] = df_preparado.apply(
        lambda x: f"{x['CNPJ BÁSICO']:>08}{x['CNPJ ORDEM']:>04}{x['CNPJ DV']:>02}", axis=1
    )
    df_preparado['CNPJ_COMPLETO'] = df_preparado['CNPJ_COMPLETO'].apply(
        lambda x: f"{x[:2]}.{x[2:5]}.{x[5:8]}/{x[8:12]}-{x[12:]}"
    )
    
    # 2. Mapear códigos para nomes usando df_paises e df_municipios
    # Garantir tipagem correta para mapeamento
    df_preparado['PAIS'] = df_preparado['PAIS'].astype(str)
    df_preparado['MUNICIPIO'] = df_preparado['MUNICIPIO'].astype(str)
    
    # Mapear códigos de PAIS
    paises_map = dict(zip(df_paises['CÓDIGO'].astype(str), df_paises['PAISES']))
    df_preparado['PAIS'] = df_preparado['PAIS'].map(paises_map)
    
    # Mapear códigos de MUNICIPIO
    municipios_map = dict(zip(df_municipios['CÓDIGO'].astype(str), df_municipios['MUNICIPIOS']))
    df_preparado['MUNICIPIO'] = df_preparado['MUNICIPIO'].map(municipios_map)
    
    # Garantir que PAIS e MUNICIPIO sejam strings após o mapeamento
    df_preparado['PAIS'] = df_preparado['PAIS'].astype(str)
    df_preparado['MUNICIPIO'] = df_preparado['MUNICIPIO'].astype(str)
    
    # 3. Criar LOGRADOURO_COMPLETO
    def criar_logradouro_completo(row):
        colunas_logradouro = ['TIPO DE LOGRADOURO', 'LOGRADOURO', 'NÚMERO', 'COMPLEMENTO', 'BAIRRO']
        
        # Verificar se todas as colunas são "Não Informado"
        todas_nao_informado = all(row[col].strip() == 'Não Informado' for col in colunas_logradouro)
        if todas_nao_informado:
            return 'Não Informado'
        
        # Construir a lista de partes
        logradouro_parts = []
        
        # TIPO DE LOGRADOURO e LOGRADOURO (juntos, com espaço entre eles)
        tipo_logradouro = []
        for col in ['TIPO DE LOGRADOURO', 'LOGRADOURO']:
            valor = row[col].strip()
            if valor != 'Não Informado':
                tipo_logradouro.append(valor)
        if tipo_logradouro:
            logradouro_parts.append(' '.join(tipo_logradouro))
        
        # Adicionar NÚMERO, COMPLEMENTO e BAIRRO
        for col in ['NÚMERO', 'COMPLEMENTO', 'BAIRRO']:
            valor = row[col].strip()
            if valor != 'Não Informado':
                logradouro_parts.append(valor)
        
        # Juntar as partes com vírgula e espaço
        logradouro_str = ', '.join(logradouro_parts)
        
        # Remover espaços extras em toda a string
        logradouro_str = ' '.join(logradouro_str.split())
        
        return logradouro_str if logradouro_str.strip() else 'Não Informado'
    
    df_preparado['LOGRADOURO_COMPLETO'] = df_preparado.apply(criar_logradouro_completo, axis=1)
    
    # 4. Criar CEP_COMPLETO
    def criar_cep_formatado(cep):
        if cep.strip() == 'Não Informado':
            return 'Não Informado'
        # Remover pontos ou outros caracteres, se houver
        cep = cep.replace('.', '').replace('-', '')
        if len(cep) == 8:
            return f"{cep[:5]}-{cep[5:]}"
        return 'Não Informado'
    
    df_preparado['CEP_COMPLETO'] = df_preparado['CEP'].apply(criar_cep_formatado)
    
    # 5. Criar LOCAL
    def criar_local_completo(row):
        colunas_local = ['MUNICIPIO', 'UF', 'PAIS', 'NOME DA CIDADE NO EXTERIOR']
        todas_nao_informado = all(row[col].strip() == 'Não Informado' for col in colunas_local)
        
        if todas_nao_informado:
            return 'Não Informado'
        
        local_parts = []
        if row['UF'].strip() == 'EX':
            # Para UF == 'EX', usamos EX, NOME DA CIDADE NO EXTERIOR e PAIS
            local_parts.append('EX')
            if row['NOME DA CIDADE NO EXTERIOR'].strip() != 'Não Informado':
                local_parts.append(row['NOME DA CIDADE NO EXTERIOR'].strip())
            if row['PAIS'].strip() != 'Não Informado':
                local_parts.append(row['PAIS'].strip())
        else:
            # Para UF != 'EX', usamos MUNICIPIO, UF e PAIS (Brasil por padrão)
            if row['MUNICIPIO'].strip() != 'Não Informado':
                local_parts.append(row['MUNICIPIO'].strip())
            if row['UF'].strip() != 'Não Informado':
                local_parts.append(row['UF'].strip())
            # Incluir o país (Brasil por padrão, a menos que PAIS indique outro valor)
            pais = row['PAIS'].strip() if row['PAIS'].strip() != 'Não Informado' else 'Brasil'
            local_parts.append(pais)
        
        # Juntar as partes e normalizar espaços
        local_str = ', '.join(local_parts)
        local_str = ' '.join(local_str.split())
        
        return local_str if local_str.strip() else 'Não Informado'
    
    df_preparado['LOCAL'] = df_preparado.apply(criar_local_completo, axis=1)
    
    # 6. Função para formatar telefone (ajustado para rejeitar zeros repetidos)
    def formatar_telefone(ddd, telefone):
        if ddd.strip() == 'Não Informado' or telefone.strip() == 'Não Informado':
            return 'Não Informado'
        # Converter para string e remover casas decimais
        ddd = str(ddd).split('.')[0].strip()
        telefone = str(telefone).split('.')[0].strip()
        # Remover espaços ou caracteres indesejados
        telefone = telefone.replace(' ', '')
        # Pegar apenas os últimos 2 dígitos do DDD
        ddd = ddd[-2:] if len(ddd) >= 2 else ddd
        # Verificar se o DDD é válido (não pode ser composto apenas por zeros ou não numérico)
        if set(ddd) == {'0'} or not ddd.isdigit():
            return 'Não Informado'
        # Verificar se o telefone é composto apenas por zeros
        if set(telefone) == {'0'}:
            return 'Não Informado'
        # Verificar comprimento do telefone
        if len(telefone) == 8:
            telefone_formatado = f"{telefone[:4]}-{telefone[4:]}"
        elif len(telefone) == 9:
            telefone_formatado = f"{telefone[:5]}-{telefone[5:]}"
        else:
            return 'Não Informado'  # Retorna "Não Informado" para números inválidos
        return f"({ddd}) {telefone_formatado}"
    
    # Criar colunas de telefone e fax formatadas
    df_preparado['TELEFONE_1'] = df_preparado.apply(
        lambda x: formatar_telefone(x['DDD 1'], x['TELEFONE 1']), axis=1
    )
    df_preparado['TELEFONE_2'] = df_preparado.apply(
        lambda x: formatar_telefone(x['DDD 2'], x['TELEFONE 2']), axis=1
    )
    df_preparado['FAX_COMPLETO'] = df_preparado.apply(
        lambda x: formatar_telefone(x['DDD DO FAX'], x['FAX']), axis=1
    )
    
    # 7. Remover colunas antigas desnecessárias
    colunas_para_remover = [
        'CNPJ BÁSICO', 'CNPJ ORDEM', 'CNPJ DV',  # Substituídas por CNPJ_COMPLETO
        'TIPO DE LOGRADOURO', 'LOGRADOURO', 'NÚMERO', 'COMPLEMENTO', 'BAIRRO', 'CEP',
        'UF', 'MUNICIPIO', 'NOME DA CIDADE NO EXTERIOR', 'PAIS',  # Substituídas por LOGRADOURO_COMPLETO, CEP_COMPLETO, LOCAL
        'DDD 1', 'TELEFONE 1', 'DDD 2', 'TELEFONE 2', 'DDD DO FAX', 'FAX'  # Substituídas por TELEFONE_1, TELEFONE_2, FAX_COMPLETO
    ]
    df_preparado = df_preparado.drop(columns=[col for col in colunas_para_remover if col in df_preparado.columns])

    return df_preparado

def criar_tabelas_contatos_e_cluster(df_preparado, libraries):
    """
    Cria as tabelas df_contatos e df_cluster a partir do DataFrame preparado e as salva como CSV
    na pasta 'pasta_tabelas_finais'. Exclui as pastas 'pasta_filtrados' e 'pasta_tratados' se existirem.

    Args:
        df_preparado (pd.DataFrame): DataFrame preparado com todas as colunas.
        libraries (dict): Dicionário com as bibliotecas importadas (pd, os, shutil, etc.).

    Returns:
        tuple: (df_contatos, df_cluster) com os DataFrames criados.
    """
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]
    os = libraries["os"]
    shutil = libraries["shutil"]

    # Verificar se o DataFrame está vazio
    if df_preparado.empty:
        print("O DataFrame preparado está vazio. Retornando DataFrames vazios.\n")
        return pd.DataFrame(), pd.DataFrame()

    # 1. Criar df_contatos
    colunas_contatos = [
        'CNPJ_COMPLETO',
        'CNAE PRIMARIO',
        'CNAE SECUNDARIO',
        'RAZAO SOCIAL/NOME EMPRESARIAL',
        'NOME_FANTASIA',
        'MATRIZ_FILIAL',
        'LOGRADOURO_COMPLETO',
        'CEP_COMPLETO',
        'LOCAL',
        'TELEFONE_1',
        'TELEFONE_2',
        'FAX_COMPLETO',
        'CORREIO ELETRÔNICO',
        'DATA DE INICIO ATIVIDADE',
        'TEM_SIMPLES_MEI',
        'SITUAÇÃO ESPECIAL',
        'DATA DA SITUAÇÃO ESPECIAL'
    ]

    # Selecionar apenas as colunas disponíveis no df_preparado
    colunas_contatos_existentes = [col for col in colunas_contatos if col in df_preparado.columns]
    df_contatos = df_preparado[colunas_contatos_existentes].copy()

    # 2. Criar df_cluster
    colunas_cluster = [
        'CNPJ_COMPLETO',
        'IDENTIFICADOR MATRIZ/FILIAL',
        'TEMPO_EMPRESA_ANOS',
        'CAPITAL SOCIAL DA EMPRESA',
        'PORTE DA EMPRESA',
        'CONTAGEM_CNAES_SECUNDARIOS',
        'CNAE_PRIMARIO_DESEJADO',
        'QTD_CNAES_DESEJADOS',
        'TEM_SITUACAO_ESPECIAL',
        'SOCIO_MAIS_ANTIGO',
        'CONTAGEM_GESTAO',
        'CONTAGEM_SOCIOS_COMUNS',
        'CONTAGEM_SOCIOS_ESPECIAIS',
        'CONTAGEM_OUTROS',
        'CONTAGEM_JOVENS',
        'CONTAGEM_MEIA_IDADE',
        'CONTAGEM_IDOSOS',
        'CONTAGEM_NAO_INFORMADO',
        'NUM_SOCIOS',
        'NUM_SOCIOS_PF',
        'NUM_SOCIOS_PJ',
        'NUM_SOCIOS_ESTRANGEIRO',
        'TEM_REPRESENTANTE_LEGAL',
        'PARTICIPA_SIMPLES_MEI'
    ]

    # Selecionar apenas as colunas disponíveis no df_preparado
    colunas_cluster_existentes = [col for col in colunas_cluster if col in df_preparado.columns]
    df_cluster = df_preparado[colunas_cluster_existentes].copy()

    # Excluir as pastas pasta_filtrados e pasta_tratados se existirem
    pastas_a_excluir = ['pasta_filtrados', 'pasta_tratados']
    sucesso = True  # Consideramos a criação das tabelas como bem-sucedida até este ponto

    for pasta in pastas_a_excluir:
        if os.path.exists(pasta):
            try:
                shutil.rmtree(pasta)
                print(f"Pasta '{pasta}' excluída com sucesso, pois não é mais necessária.\n")
            except Exception as e:
                print(f"Erro ao excluir a pasta '{pasta}': {e}\n")
                sucesso = False  # Marcar como falha apenas para esta pasta
        else:
            print(f"A pasta '{pasta}' não existe, nada a excluir.\n")

    if not sucesso:
        print("Algumas pastas não foram excluídas devido a erros, mas o processamento das tabelas foi concluído.\n")

    return df_contatos, df_cluster

def adicionar_flags_inconsistencias(libraries, df_cluster, df_contatos):
    """
    Adiciona flags de inconsistência aos DataFrames df_cluster e df_contatos com base em regras específicas.
    - df_cluster recebe a coluna FLAG_CONSISTENCIA com a contagem de inconsistências.
    - df_contatos recebe a coluna FLAG_CONSISTENCIA_TEXTO com a descrição textual das inconsistências.

    Args:
        libraries (dict): Dicionário com as bibliotecas importadas (ex.: pd).
        df_cluster (pd.DataFrame): DataFrame com variáveis para clusterização e outras métricas.
        df_contatos (pd.DataFrame): DataFrame com informações de contato das empresas.

    Returns:
        tuple: (df_cluster, df_contatos) com os DataFrames atualizados.
    """
    print("Iniciando adição de flags de inconsistência aos DataFrames...\n")
    
    # Acessar as bibliotecas do dicionário
    pd = libraries["pd"]
    
    # Verificar se CNPJ_COMPLETO está presente em ambos os DataFrames
    if 'CNPJ_COMPLETO' not in df_cluster.columns or 'CNPJ_COMPLETO' not in df_contatos.columns:
        raise ValueError("A coluna CNPJ_COMPLETO deve estar presente em ambos os DataFrames (df_cluster e df_contatos).")
    
    # Converter colunas para numérico em df_cluster
    colunas = ['CAPITAL SOCIAL DA EMPRESA', 'PARTICIPA_SIMPLES_MEI', 'PORTE DA EMPRESA', 
               'TEMPO_EMPRESA_ANOS', 'SOCIO_MAIS_ANTIGO']
    for col in colunas:
        if col in df_cluster.columns:
            df_cluster[col] = pd.to_numeric(df_cluster[col], errors='coerce')
    
    # Inicializar colunas temporárias em df_cluster
    df_cluster['FLAGS_LISTA'] = [[] for _ in range(len(df_cluster))]
    df_cluster['FLAG_CONSISTENCIA_TEMP'] = 'Consistente'
    
    # 1. CAPITAL SOCIAL DA EMPRESA vs. PARTICIPA_SIMPLES_MEI
    limite_simples = 4800000  # R$ 4,8 milhões
    cond_simples = (df_cluster['PARTICIPA_SIMPLES_MEI'] == 1) & ((df_cluster['CAPITAL SOCIAL DA EMPRESA'] > limite_simples) | (df_cluster['PORTE DA EMPRESA'] == 5))
    print(f"Inconsistências: PARTICIPA_SIMPLES_MEI = 1, CAPITAL SOCIAL > R$ {limite_simples}, ou PORTE DA EMPRESA = 5")
    print(f"Total de casos: {len(df_cluster[cond_simples])}")
    df_cluster.loc[cond_simples, 'FLAGS_LISTA'] = df_cluster.loc[cond_simples, 'FLAGS_LISTA'].apply(lambda x: x + ['Inconsistencia_Simples'])
    
    # 2. CAPITAL SOCIAL DA EMPRESA vs. PORTE DA EMPRESA
    limites_porte = {1: 360000, 3: 4800000}  # R$ 360 mil para Micro, R$ 4,8M para Pequena
    for porte, limite in limites_porte.items():
        cond_porte = (df_cluster['PORTE DA EMPRESA'] == porte) & (df_cluster['CAPITAL SOCIAL DA EMPRESA'] > limite)
        print(f"\nInconsistências: PORTE DA EMPRESA = {porte} e CAPITAL SOCIAL > R$ {limite}")
        print(f"Total de casos: {len(df_cluster[cond_porte])}")
        df_cluster.loc[cond_porte, 'FLAGS_LISTA'] = df_cluster.loc[cond_porte, 'FLAGS_LISTA'].apply(lambda x: x + ['Inconsistencia_Porte'])
    
    # 3. CAPITAL SOCIAL DA EMPRESA = 0
    cond_capital_zero = df_cluster['CAPITAL SOCIAL DA EMPRESA'] == 0
    print(f"\nInconsistências: CAPITAL SOCIAL DA EMPRESA = 0")
    print(f"Total de casos: {len(df_cluster[cond_capital_zero])}")
    df_cluster.loc[cond_capital_zero, 'FLAGS_LISTA'] = df_cluster.loc[cond_capital_zero, 'FLAGS_LISTA'].apply(lambda x: x + ['Inconsistencia_Capital_Zero'])
    
    # 4. TEMPO_EMPRESA_ANOS vs. SOCIO_MAIS_ANTIGO
    cond_tempo = df_cluster['SOCIO_MAIS_ANTIGO'] > df_cluster['TEMPO_EMPRESA_ANOS']
    print(f"\nInconsistências: SOCIO_MAIS_ANTIGO > TEMPO_EMPRESA_ANOS")
    print(f"Total de casos: {len(df_cluster[cond_tempo])}")
    df_cluster.loc[cond_tempo, 'FLAGS_LISTA'] = df_cluster.loc[cond_tempo, 'FLAGS_LISTA'].apply(lambda x: x + ['Inconsistencia_Tempo_Socio'])
    
    # Atualizar FLAG_CONSISTENCIA em df_cluster (contagem de inconsistências)
    df_cluster['FLAG_CONSISTENCIA'] = df_cluster['FLAGS_LISTA'].apply(lambda x: len(x))
    
    # Criar FLAG_CONSISTENCIA_TEXTUAL temporária para df_cluster
    df_cluster['FLAG_CONSISTENCIA_TEXTUAL'] = df_cluster['FLAGS_LISTA'].apply(lambda x: 'Consistente' if len(x) == 0 else '|'.join(x))
    
    # Mesclar FLAG_CONSISTENCIA_TEXTUAL com df_contatos usando CNPJ_COMPLETO
    df_contatos_merged = df_contatos.merge(
        df_cluster[['CNPJ_COMPLETO', 'FLAG_CONSISTENCIA_TEXTUAL']],
        on='CNPJ_COMPLETO',
        how='left'
    )
    df_contatos_merged['FLAG_CONSISTENCIA_TEXTO'] = df_contatos_merged['FLAG_CONSISTENCIA_TEXTUAL'].fillna('Consistente')
    df_contatos_merged = df_contatos_merged.drop(columns=['FLAG_CONSISTENCIA_TEXTUAL'])
    
    # Atualizar df_contatos in-place
    df_contatos.drop(columns=['FLAG_CONSISTENCIA', 'FLAG_CONSISTENCIA_TEXTO'], errors='ignore', inplace=True)
    df_contatos['FLAG_CONSISTENCIA_TEXTO'] = df_contatos_merged['FLAG_CONSISTENCIA_TEXTO']
    
    # Remover colunas temporárias de df_cluster
    df_cluster.drop(columns=['FLAGS_LISTA', 'FLAG_CONSISTENCIA_TEMP', 'FLAG_CONSISTENCIA_TEXTUAL'], inplace=True)
    
    # Resumo final
    print("\nResumo de Flags na df_contatos (FLAG_CONSISTENCIA_TEXTO):")
    print(df_contatos['FLAG_CONSISTENCIA_TEXTO'].value_counts())
    print("\nDistribuição de contagem de inconsistências na df_cluster (FLAG_CONSISTENCIA):")
    print(df_cluster['FLAG_CONSISTENCIA'].value_counts())

    return df_cluster, df_contatos

def adicionar_variaveis(libraries, df_cluster):
    """
    Adiciona novas variáveis derivadas ao DataFrame df_cluster com base em colunas existentes.
    
    Args:
        libraries (dict): Dicionário com as bibliotecas importadas (ex.: np).
        df_cluster (pd.DataFrame): DataFrame contendo as colunas base para cálculo das variáveis.
    
    Returns:
        pd.DataFrame: df_cluster atualizado com as novas variáveis.
    
    Novas Variáveis Criadas:
    1. INDICE_MADUREZ: Média de TEMPO_EMPRESA_ANOS, SOCIO_MAIS_ANTIGO e log1p(CAPITAL SOCIAL DA EMPRESA),
       representando a maturidade empresarial. Fórmula: (TEMPO_EMPRESA_ANOS + SOCIO_MAIS_ANTIGO + log1p(CAPITAL)) / 3.
    2. DIVERSIDADE_SOCIOS: Entropia calculada a partir das proporções de CONTAGEM_JOVENS, CONTAGEM_MEIA_IDADE
       e CONTAGEM_IDOSOS, indicando a diversidade etária dos sócios. Fórmula: -Σ(p_i * log(p_i)),
       onde p_i é a proporção de cada faixa etária, com 1e-10 para evitar log(0).
    3. TAXA_CRESCIMENTO: Potencial de crescimento baseado no logaritmo de CAPITAL SOCIAL DA EMPRESA
       dividido por TEMPO_EMPRESA_ANOS, ajustado por PORTE_DA_EMPRESA (mapeado para 0.25, 0.5, 0.75).
       Fórmula: (log1p(CAPITAL) / TEMPO_EMPRESA_ANOS) * (1 - PORTE_DA_EMPRESA).
    4. INDICE_ESTRUTURA: Média de IDENTIFICADOR MATRIZ/FILIAL e PARTICIPA_SIMPLES_MEI, indicando a estrutura organizacional.
       Fórmula: (IDENTIFICADOR MATRIZ/FILIAL + PARTICIPA_SIMPLES_MEI) / 2.
    5. RISCO_OPERACIONAL: Proporção de FLAG_CONSISTENCIA dividida por 3 (máximo de flags), limitada a 1,
       refletindo o risco operacional com base em inconsistências. Fórmula: min(FLAG_CONSISTENCIA / 3, 1).
    6. INDICE_INOVACAO: Indicador de inovação baseado em CONTAGEM_JOVENS, logaritmo de CAPITAL SOCIAL DA EMPRESA
       e TEMPO_EMPRESA_ANOS. Fórmula: (CONTAGEM_JOVENS * log1p(CAPITAL)) / (TEMPO_EMPRESA_ANOS + 1e-10).
    7. PROPORCAO_CNAES_DESEJADOS: Proporção de QTD_CNAES_DESEJADOS em relação ao total de CNAEs (primário + secundários).
       Fórmula: QTD_CNAES_DESEJADOS / (CONTAGEM_CNAES_SECUNDARIOS + 1), com clipping para valores não-negativos.
    """
    print("Iniciando adição de novas variaveis...\n")
    
    # Acessar as bibliotecas do dicionário
    np = libraries["np"]
    
    # Tratar valores ausentes e zeros
    df_cluster = df_cluster.replace([np.inf, -np.inf], np.nan)  # Substituir infinitos por NaN
    df_cluster = df_cluster.fillna(0)  # Substituir NaN por 0 (ajuste conforme necessário)
    df_cluster = df_cluster.replace(0, 1e-10)  # Evitar divisão por zero

    # Criar novas variáveis
    # 1. Índice de Maturidade Empresarial
    df_cluster.loc[:, 'INDICE_MADUREZ'] = (df_cluster['TEMPO_EMPRESA_ANOS'] + df_cluster['SOCIO_MAIS_ANTIGO'] + np.log1p(df_cluster['CAPITAL SOCIAL DA EMPRESA'])) / 3

    # 2. Diversidade de Sócios por Faixa Etária (Entropia)
    total_socios = df_cluster['CONTAGEM_JOVENS'] + df_cluster['CONTAGEM_MEIA_IDADE'] + df_cluster['CONTAGEM_IDOSOS']
    df_cluster.loc[:, 'DIVERSIDADE_SOCIOS'] = -((df_cluster['CONTAGEM_JOVENS'] / total_socios * np.log(df_cluster['CONTAGEM_JOVENS'] / total_socios + 1e-10)) +
                                    (df_cluster['CONTAGEM_MEIA_IDADE'] / total_socios * np.log(df_cluster['CONTAGEM_MEIA_IDADE'] / total_socios + 1e-10)) +
                                    (df_cluster['CONTAGEM_IDOSOS'] / total_socios * np.log(df_cluster['CONTAGEM_IDOSOS'] / total_socios + 1e-10)))

    # 3. Taxa de Crescimento Potencial
    porte_map = {1: 0.25, 3: 0.5, 5: 0.75}  # Ajuste conforme o significado real
    df_cluster['PORTE_DA_EMPRESA'] = df_cluster['PORTE DA EMPRESA'].map(porte_map).fillna(0)
    df_cluster.loc[:, 'TAXA_CRESCIMENTO'] = (np.log1p(df_cluster['CAPITAL SOCIAL DA EMPRESA']) / df_cluster['TEMPO_EMPRESA_ANOS']) * (1 - df_cluster['PORTE_DA_EMPRESA'])

    # 4. Indicador de Estrutura Organizacional
    df_cluster.loc[:, 'INDICE_ESTRUTURA'] = (df_cluster['IDENTIFICADOR MATRIZ/FILIAL'].astype(int) + df_cluster['PARTICIPA_SIMPLES_MEI'].astype(int)) / 2

    # 5. Risco Operacional
    df_cluster.loc[:, 'RISCO_OPERACIONAL'] = np.minimum(df_cluster['FLAG_CONSISTENCIA'] / 3, 1.0)

    # 6. Índice de Inovação
    df_cluster.loc[:, 'INDICE_INOVACAO'] = (df_cluster['CONTAGEM_JOVENS'] * np.log1p(df_cluster['CAPITAL SOCIAL DA EMPRESA'])) / (df_cluster['TEMPO_EMPRESA_ANOS'] + 1e-10)

    # 7. Proporção de cnaes desejados
    # Garantir que as contagens sejam não-negativas
    df_cluster['QTD_CNAES_DESEJADOS'] = df_cluster['QTD_CNAES_DESEJADOS'].clip(lower=0)
    df_cluster['CONTAGEM_CNAES_SECUNDARIOS'] = df_cluster['CONTAGEM_CNAES_SECUNDARIOS'].clip(lower=0)

    # Calcular o total de CNAEs (primário + secundários)
    total_cnaes = df_cluster['CONTAGEM_CNAES_SECUNDARIOS'] + 1

    # Garantir que QTD_CNAES_DESEJADOS não exceda o total de CNAEs
    df_cluster['QTD_CNAES_DESEJADOS'] = np.minimum(df_cluster['QTD_CNAES_DESEJADOS'], total_cnaes)

    # Calcular a proporção de CNAEs desejados
    df_cluster.loc[:, 'PROPORCAO_CNAES_DESEJADOS'] = df_cluster['QTD_CNAES_DESEJADOS'] / total_cnaes

    return df_cluster

def criar_tabela_powerbi(libraries, df_cluster, df_contatos, create_powerbi_table=True):
    """
    Cria uma tabela para o Power BI a partir de df_cluster e df_contatos, e prepara df_cluster
    para a clusterização com padronização das variáveis.

    Args:
        libraries (dict): Dicionário com as bibliotecas importadas (ex.: StandardScaler, os, np).
        df_cluster (pd.DataFrame): DataFrame com variáveis para clusterização e outras métricas.
        df_contatos (pd.DataFrame): DataFrame com informações de contato das empresas.
        create_powerbi_table (bool, optional): Define se a tabela para Power BI será criada.
            Padrão é True. Se False, apenas prepara df_cluster.

    Returns:
        tuple: (df_powerbi, df_cluster) onde:
            - df_powerbi (pd.DataFrame): Tabela combinada para uso no Power BI (se create_powerbi_table for True).
            - df_cluster (pd.DataFrame): DataFrame ajustado e padronizado para clusterização.
    """
    print("Iniciando criação da tabela para o Power BI e preparação do df_cluster...\n")

    # Acessar as bibliotecas do dicionário
    StandardScaler = libraries["StandardScaler"]
    np = libraries["np"]

    # Criar cópia local de df_contatos com colunas selecionadas
    df_local = df_contatos[['CNPJ_COMPLETO', 'LOCAL', 'FLAG_CONSISTENCIA_TEXTO', 'SITUAÇÃO ESPECIAL', 'MATRIZ_FILIAL']].copy()

    # Inicializar df_powerbi apenas se create_powerbi_table for True
    df_powerbi = None
    if create_powerbi_table:
        # Criar tabela para Power BI juntando df_cluster e df_local
        df_powerbi = df_cluster.copy()
        df_powerbi = df_powerbi.replace(1e-10, 0)
        df_powerbi = df_powerbi.merge(
            df_local,
            on='CNPJ_COMPLETO',
            how='left'
        )
        print("Tabela Power BI criada com sucesso, combinando df_cluster e colunas de LOCAL de df_contatos.")

    # Ajustar df_cluster para clusterização
    # Selecionar apenas as colunas necessárias para o modelo
    df_cluster = df_cluster[['CNPJ_COMPLETO', 'TAXA_CRESCIMENTO', 'INDICE_INOVACAO']].copy()

    # Tratar valores ausentes e evitar log de zero
    # Substituir infinitos por NaN e NaN por 0
    df_cluster = df_cluster.replace([np.inf, -np.inf], np.nan).fillna(0)
    # Substituir zeros por 1e-10 para evitar erros em cálculos futuros
    df_cluster['TAXA_CRESCIMENTO'] = df_cluster['TAXA_CRESCIMENTO'].replace(0, 1e-10)
    df_cluster['INDICE_INOVACAO'] = df_cluster['INDICE_INOVACAO'].replace(0, 1e-10)

    # Definir colunas a serem padronizadas para o modelo de clusterização
    colunas_padronizacao = ['TAXA_CRESCIMENTO', 'INDICE_INOVACAO']

    # Aplicar padronização usando StandardScaler
    scaler = StandardScaler()
    df_cluster[colunas_padronizacao] = scaler.fit_transform(df_cluster[colunas_padronizacao])
    print("\ndf_cluster padronizado com StandardScaler para TAXA_CRESCIMENTO e INDICE_INOVACAO.")

    return df_powerbi, df_cluster

def clusterizacao(libraries, df_cluster, df_contatos, df_powerbi, pasta_tabelas_finais):
    """
    Executa a clusterização com K-Means, nomeia os clusters, salva referências para consistência futura,
    adiciona os nomes dos clusters a df_contatos e df_powerbi, e salva todas as tabelas na pasta especificada.
    """
    print("Iniciando clusterização e nomeação dos clusters...\n")

    # Acessar as bibliotecas do dicionário
    KMeans = libraries["KMeans"]
    silhouette_score = libraries["silhouette_score"]
    pairwise_distances = libraries["pairwise_distances"]
    os = libraries["os"]
    pd = libraries["pd"]
    np = libraries["np"]

    # Selecionar apenas as colunas finais para clusterização
    df_cluster_4 = df_cluster[['TAXA_CRESCIMENTO', 'INDICE_INOVACAO']].values

    # Aplicar K-Means com k=4
    kmeans = KMeans(n_clusters=4, n_init=50, max_iter=300, tol=1e-4, random_state=42)
    clusters_kmeans = kmeans.fit_predict(df_cluster_4)
    silhouette_kmeans = silhouette_score(df_cluster_4, clusters_kmeans)
    print(f"K-Means k=4: Silhouette Score={silhouette_kmeans:.5f}\n")

    # Caminho para o arquivo de centróides de referência
    centroids_ref_file = os.path.join(pasta_tabelas_finais, 'centroids_reference_k4.csv')

    # Verificar se existe um arquivo de centróides de referência
    if os.path.exists(centroids_ref_file):
        # Carregar centróides de referência
        centroids_ref_df = pd.read_csv(centroids_ref_file)
        centroids_ref = centroids_ref_df[['TAXA_CRESCIMENTO', 'INDICE_INOVACAO']].values
        cluster_names = dict(zip(centroids_ref_df['Cluster_ID'], centroids_ref_df['Cluster_Name']))

        # Comparar os novos centróides com os de referência
        new_centroids = kmeans.cluster_centers_
        distance_matrix = pairwise_distances(new_centroids, centroids_ref, metric='euclidean')
        mapping = np.argmin(distance_matrix, axis=1)
        # Reatribuir os rótulos
        new_clusters = np.zeros_like(clusters_kmeans)
        for new_label, ref_label in enumerate(mapping):
            new_clusters[clusters_kmeans == new_label] = ref_label
        clusters_kmeans = new_clusters
    else:
        # Salvar os centróides de referência (primeira execução) com nomes baseados nos valores
        centroids = kmeans.cluster_centers_
        # Criar um DataFrame com os centroides para facilitar a ordenação
        centroids_df = pd.DataFrame({
            'Cluster_ID': range(4),
            'TAXA_CRESCIMENTO': centroids[:, 0],
            'INDICE_INOVACAO': centroids[:, 1]
        })
        # Ordenar por uma métrica combinada (TAXA_CRESCIMENTO + INDICE_INOVACAO descendente)
        centroids_df['Score'] = centroids_df['TAXA_CRESCIMENTO'] + centroids_df['INDICE_INOVACAO']
        centroids_df = centroids_df.sort_values(by='Score', ascending=False).reset_index(drop=True)

        # Atribuir nomes com base na ordenação e características
        cluster_names = {}
        for idx, row in centroids_df.iterrows():
            cluster_id = row['Cluster_ID']
            tc = row['TAXA_CRESCIMENTO']
            ii = row['INDICE_INOVACAO']
            if idx == 0:  # Maior Score
                cluster_names[cluster_id] = 'Inovadores Rápidos'
            elif idx == 1:  # Segundo maior Score
                if tc > 3 and ii < 0:  # Alto crescimento, baixa inovação
                    cluster_names[cluster_id] = 'Crescimento Rápido sem Inovação'
                else:
                    cluster_names[cluster_id] = 'Crescimento Tradicional'
            elif idx == 2:  # Terceiro maior Score
                if tc > 0 and ii > 0:
                    cluster_names[cluster_id] = 'Crescimento Tradicional'
                else:
                    cluster_names[cluster_id] = 'Estagnados'
            else:  # Menor Score
                cluster_names[cluster_id] = 'Estagnados'

        # Salvar os centróides com os nomes atribuídos
        centroids_df['Cluster_Name'] = centroids_df['Cluster_ID'].map(cluster_names)
        centroids_df = centroids_df[['Cluster_ID', 'Cluster_Name', 'TAXA_CRESCIMENTO', 'INDICE_INOVACAO']]
        centroids_df.to_csv(centroids_ref_file, index=False)
        print(f"Centróides de referência salvos em '{centroids_ref_file}'.")

    # Adicionar os clusters ao df_cluster
    df_cluster['Cluster'] = clusters_kmeans
    df_cluster['Cluster_Name'] = df_cluster['Cluster'].map(lambda x: cluster_names.get(x, "Desconhecido"))

    # Adicionar Cluster_Name a df_contatos
    df_contatos = df_contatos.merge(
        df_cluster[['CNPJ_COMPLETO', 'Cluster_Name']],
        on='CNPJ_COMPLETO',
        how='left'
    )

    # Adicionar Cluster_Name a df_powerbi (se df_powerbi não for None)
    if df_powerbi is not None:
        df_powerbi = df_powerbi.merge(
            df_cluster[['CNPJ_COMPLETO', 'Cluster_Name']],
            on='CNPJ_COMPLETO',
            how='left'
        )

    # Salvar as tabelas como CSV
    df_contatos.to_csv(os.path.join(pasta_tabelas_finais, 'contatos.csv'), index=False)
    df_cluster.to_csv(os.path.join(pasta_tabelas_finais, 'cluster.csv'), index=False)
    if df_powerbi is not None:
        df_powerbi.to_csv(os.path.join(pasta_tabelas_finais, 'powerbi.csv'), index=False)

    # Exibir resumo dos arquivos salvos
    print(f"Tabelas criadas, tratadas e salvas com sucesso em '{pasta_tabelas_finais}':")
    print(f"contatos.csv: {df_contatos.shape[0]} linhas, {df_contatos.shape[1]} colunas")
    print(f"cluster.csv: {df_cluster.shape[0]} linhas, {df_cluster.shape[1]} colunas")
    if df_powerbi is not None:
        print(f"powerbi.csv: {df_powerbi.shape[0]} linhas, {df_powerbi.shape[1]} colunas")
    else:
        print("powerbi.csv: Não gerado (df_powerbi é None).")

    return df_powerbi, df_contatos

if __name__ == "__main__":

    libraries = setup_libraries()

    url_dados_abertos, pasta_zip, pasta_extracao, pasta_filtrados, pasta_tratados, pasta_tabelas_finais = preparar_pasta(libraries)

    local_paths = download_zip_files(libraries, url_dados_abertos, pasta_zip, max_workers=8)

    extracted_files = extrair_e_renomear_csv(libraries, pasta_zip, pasta_extracao)

    df_estabelecimentos_filtrados = filtrar_estabelecimentos(
        libraries, 
        pasta_extracao, 
        pasta_filtrados, 
        libraries['cnaes_desejados'], 
        chunk_size=10000
    )

    df_qualificacoes, df_motivos, df_naturezas, df_cnaes, df_municipios, df_paises = processar_arquivos_dominio(
        libraries, 
        pasta_extracao, 
        pasta_filtrados
    )

    df_empresas_filtradas, df_socios_filtrados, df_simples_filtrados = filtrar_e_concatenar_arquivos(
        libraries,
        pasta_extracao,
        pasta_filtrados,
        df_estabelecimentos_filtrados,
        tipos_arquivo=['Empresas', 'Socios', 'Simples'],
        columns_list=[libraries["columns_empresas"], libraries["columns_socios"], libraries["columns_simples"]],
        chunk_size=10000
    )

    df_estabelecimentos_tratado = tratar_estabelecimentos(
        df_estabelecimentos_filtrados,
        libraries, df_cnaes, libraries['cnaes_desejados'],
        pasta_tratados)

    df_socios_agg = tratar_socios(df_socios_filtrados, libraries, pasta_tratados)

    df_empresas_tratado = tratar_empresas(df_empresas_filtradas, libraries, pasta_tratados)

    df_simples_tratado = tratar_simples(df_simples_filtrados, libraries, pasta_tratados)

    df_unificado = unificar_tabelas(
        libraries,
        df_estabelecimentos_tratado,
        df_empresas_tratado,
        df_socios_agg,
        df_simples_tratado
    )

    df_unificado_tratado = tratar_unificado(df_unificado, libraries, pasta_tratados)

    df_preparado = preparar_unificado(df_unificado_tratado, libraries, df_paises, df_municipios)

    df_contatos, df_cluster = criar_tabelas_contatos_e_cluster(df_preparado, libraries)

    df_cluster, df_contatos = adicionar_flags_inconsistencias(libraries, df_cluster, df_contatos)

    df_cluster = adicionar_variaveis(libraries, df_cluster)

    df_powerbi, df_cluster = criar_tabela_powerbi(libraries, df_cluster, df_contatos)

    df_powerbi, df_contatos = clusterizacao(libraries, df_cluster, df_contatos, df_powerbi, pasta_tabelas_finais)