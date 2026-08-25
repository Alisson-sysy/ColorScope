# ColorScope

## Language

- [English](#english)
- [Português](#português)

## English

Desktop application to estimate the percentage of color coverage in images. The tool analyzes all compatible images in a folder and shows the result individually.

The main goal is to help students and other people who need to calculate the coverage of a specific color in a set of images.


## Important Considerations

ColorScope analyzes colors based solely on the pixels contained in the input images. Therefore, the results may be affected by several factors, including:

* **Lighting:** Different lighting conditions can significantly change how colors are represented in an image.
* **Shadows:** Shadows may cause colors to appear darker or different from their original appearance.
* **Camera settings:** Exposure, white balance, ISO, and other camera settings can affect color representation.
* **Image quality:** Resolution, compression, and image processing can influence the analysis.
* **Reflections and brightness:** Reflections, glare, and highly illuminated areas may interfere with color detection.
* **Environmental conditions:** The surrounding environment and light sources can affect the colors captured by the camera.

Because of these factors, the results provided by ColorScope should be considered **estimates rather than precise physical measurements**.

The project is intended primarily as a **supporting and analytical tool** and can serve as a foundation for other projects that require image-based color analysis. It should not be used as the sole source of information when high-precision color measurements are required.

## limitations
- The analysis depends on the image colors and lighting. The percentage is an estimate based on color classification only.
- At the moment, it is not possible to choose a desired color range. This means the project can only detect green tones based on the HSV range implemented by OpenCV.
- Images that cannot be read are ignored.
- The current version rejects folders whose path contains spaces or accented characters. Choose a simple path such as `C:\Images\green_area`.
- If no compatible image is found, the export button remains disabled.

## Project Background

ColorScope was initially developed as a tool to calculate the coverage of green colors in images, with the goal of supporting the detection and analysis of weeds in agricultural images.

The initial version focuses specifically on green tones using the HSV color space. This approach provides a foundation for identifying areas of interest based on their color characteristics.

The long-term goal of the project is to make ColorScope a more flexible and general-purpose image color analysis tool, allowing users to define their own color ranges and analyze different colors in a wide variety of images and applications.

Future versions may allow users to select and customize HSV color ranges according to their specific needs, making the tool suitable for applications beyond weed detection.


## Download

Download the ready-to-use Windows version using the link below:

**[Download CalculadoraAreaVerde.exe](LINK_DIRETO_PARA_O_EXECUTAVEL)**

After downloading, save the file in a preferred folder. Windows may show a security warning for files downloaded from the internet; only open it if it comes from a trusted source.

## How to use

1. Open `CalculadoraAreaVerde.exe`.
2. Click **Choose folder** and select the folder containing the images.
3. Wait for the analysis and check the percentage displayed for each file.
4. Click **Save results as CSV** to choose where to export the results.

The supported formats are `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tif`, `.tiff`, and `.webp`. Only files directly inside the selected folder are analyzed; subfolders are not scanned.

The CSV contains the columns `Image` and `Green coverage (%)`. The file uses `;` as the separator and is saved using UTF-8 with BOM, which is compatible with Excel in English-based setups.

## Executable requirements

- Windows;
- a folder with images in the supported formats;

## Technical documentation

### Architecture

The project is composed of:

- `main.py`: graphical interface, folder selection, image processing, and result export;
- `style.py`: reusable visual component styling;
- `ColorScope.ico`: application icon;
- `CalculadoraAreaVerde.spec`: PyInstaller packaging configuration.

The interface uses Tkinter. Image processing uses OpenCV (`cv2`) and NumPy (`numpy`).

### Calculation algorithm

For each compatible file, the program:

1. loads the image with `cv2.imread`;
2. converts the image from BGR to HSV;
3. creates a mask with `cv2.inRange`, using the HSV bounds `[35, 25, 30]` and `[85, 255, 255]`;
4. counts the pixels classified as green;
5. calculates coverage using the formula:

	`coverage (%) = (green pixels / total pixels) * 100`

Results are ordered by file name and displayed with two decimal places.

### Run in development mode

With the virtual environment configured, install the dependencies and run:

```powershell
.\venv\Scripts\python.exe -m pip install opencv-python numpy pyinstaller
.\venv\Scripts\python.exe .\main.py
```

### Generate the executable


```powershell
.\venv\Scripts\python.exe -m PyInstaller --onefile --windowed --clean --name ColorScope --icon .\ColorScope.ico --add-data "ColorScope.ico;." .\main.py
```

When distributing a new version, update the link in the [Download](#download) section to point directly to the new `.exe`.


# ColorScope (Português)

## Menu

- [English](#english)
- [Português](#português)

## Português

Aplicativo desktop para estimar a porcentagem de cobertura de uma cor em imagens. A ferramenta analisa todas as imagens compatíveis em uma pasta e mostra o resultado individualmente.

O principal objetivo é ajudar estudantes e outras pessoas que precisam calcular a cobertura de uma cor específica em um conjunto de imagens.


## Considerações importantes

O ColorScope analisa as cores com base apenas nos pixels contidos nas imagens de entrada. Portanto, os resultados podem ser afetados por vários fatores, incluindo:

* **Iluminação:** Diferentes condições de iluminação podem alterar significativamente a forma como as cores são representadas em uma imagem.
* **Sombras:** Sombras podem fazer com que as cores pareçam mais escuras ou diferentes da cor original.
* **Configurações da câmera:** Exposição, balanço de branco, ISO e outras configurações da câmera podem afetar a representação das cores.
* **Qualidade da imagem:** Resolução, compressão e processamento da imagem podem influenciar a análise.
* **Reflexos e brilho:** Reflexos, claridade intensa e áreas muito iluminadas podem interferir na detecção das cores.
* **Condições ambientais:** O ambiente ao redor e as fontes de luz podem afetar as cores capturadas pela câmera.

Devido a esses fatores, os resultados fornecidos pelo ColorScope devem ser considerados **estimativas, e não medições físicas precisas**.

O projeto é destinado principalmente a ser uma **ferramenta de apoio e análise** e pode servir como base para outros projetos que exijam análise de cores em imagens. Ele não deve ser usado como única fonte de informação quando forem necessárias medições de alta precisão.

## limitações
- A análise depende das cores e da iluminação da imagem. A porcentagem é uma estimativa baseada apenas na classificação das cores.
- No momento, não é possível escolher um intervalo de cores desejado. Isso significa que o projeto só consegue detectar tons de verde com base no intervalo HSV implementado pelo OpenCV.
- Imagens que não podem ser lidas são ignoradas.
- A versão atual rejeita pastas cujo caminho contém espaços ou caracteres acentuados. Escolha um caminho simples, como `C:\Images\green_area`.
- Se nenhuma imagem compatível for encontrada, o botão de exportação permanece desabilitado.

## Contexto do projeto

O ColorScope foi desenvolvido inicialmente como uma ferramenta para calcular a cobertura de tons de verde em imagens, com o objetivo de apoiar a detecção e a análise de ervas daninhas em imagens agrícolas.

A versão inicial concentra-se especificamente em tons de verde usando o espaço de cores HSV. Essa abordagem fornece uma base para identificar áreas de interesse.

O objetivo de longo prazo do projeto é tornar o ColorScope uma ferramenta de análise de cores mais flexível e de uso geral, permitindo que os usuários definam seus próprios intervalos de cores e analisem diferentes cores em uma grande variedade de imagens e aplicações.

Versões futuras poderão permitir que os usuários selecionem e personalizem intervalos HSV de acordo com suas necessidades específicas, tornando a ferramenta adequada para aplicações além da detecção de ervas daninhas.


## Download

Baixe a versão do Windows pronta para uso usando o link abaixo:

**[Baixar CalculadoraAreaVerde.exe](LINK_DIRETO_PARA_O_EXECUTAVEL)**

Após o download, salve o arquivo em uma pasta de sua preferência. O Windows pode exibir um aviso de segurança para arquivos baixados da internet; abra o arquivo somente se ele vier de uma fonte confiável.

## Como usar

1. Abra `CalculadoraAreaVerde.exe`.
2. Clique em **Choose folder** e selecione a pasta que contém as imagens.
3. Aguarde a análise e verifique a porcentagem exibida para cada arquivo.
4. Clique em **Save results as CSV** para escolher onde exportar os resultados.

Os formatos compatíveis são `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tif`, `.tiff` e `.webp`. Somente os arquivos diretamente dentro da pasta selecionada são analisados; subpastas não são verificadas.

O CSV contém as colunas `Image` e `Green coverage (%)`. O arquivo usa `;` como separador e é salvo usando UTF-8 com BOM, o que é compatível com o Excel em configurações baseadas no inglês.

## Requisitos do executável

- Windows;
- uma pasta com imagens nos formatos compatíveis;

## Documentação técnica

### Arquitetura

O projeto é composto por:

- `main.py`: interface gráfica, seleção de pasta, processamento das imagens e exportação dos resultados;
- `style.py`: estilização de componentes visuais reutilizáveis;
- `ColorScope.ico`: ícone da aplicação;
- `CalculadoraAreaVerde.spec`: configuração de empacotamento do PyInstaller.

A interface usa Tkinter. O processamento de imagens usa OpenCV (`cv2`) e NumPy (`numpy`).

### Algoritmo de cálculo

Para cada arquivo compatível, o programa:

1. carrega a imagem com `cv2.imread`;
2. converte a imagem de BGR para HSV;
3. cria uma máscara com `cv2.inRange`, usando os limites HSV `[35, 25, 30]` e `[85, 255, 255]`;
4. conta os pixels classificados como verdes;
5. calcula a cobertura usando a fórmula:

	`cobertura (%) = (pixels verdes / total de pixels) * 100`

Os resultados são ordenados pelo nome do arquivo e exibidos com duas casas decimais.

### Executar em modo de desenvolvimento

Com o ambiente virtual configurado, instale as dependências e execute:

```powershell
.\venv\Scripts\python.exe -m pip install opencv-python numpy pyinstaller
.\venv\Scripts\python.exe .\main.py
```

### Gerar o executável

```powershell
.\venv\Scripts\python.exe -m PyInstaller --onefile --windowed --clean --name ColorScope --icon .\ColorScope.ico --add-data "ColorScope.ico;." .\main.py
```

Ao distribuir uma nova versão, atualize o link na seção [Download](#download) para apontar diretamente para o novo `.exe`.

