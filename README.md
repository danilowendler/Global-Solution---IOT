# Argus Operator Interface - IoB

## Descrição da Solução
Como parte do ecossistema de rastreamento de detritos espaciais (Argus), este módulo de **Internet of Behaviors (IoB)** utiliza Visão Computacional para monitorar o comportamento do operador. Em situações de emergência orbital (Síndrome de Kessler), o operador pode acionar um *Emergency Override* sem a necessidade de tocar no painel de controle, utilizando apenas gestos físicos capturados em tempo real pela webcam. 

* **Mão Aberta:** Mantém o rastreamento autônomo ativo.
* **Mão Fechada (Punho):** Aciona a parada de emergência e intercede no sistema.

## Bibliotecas Utilizadas
* **OpenCV (`cv2`):** Responsável por capturar o feed de vídeo da webcam em tempo real, processar a matriz de pixels, converter padrões de cores e renderizar a interface gráfica (HUD) na tela.
* **MediaPipe (`mediapipe`):** Responsável por carregar o modelo de rede neural pré-treinado para detectar as mãos e extrair as coordenadas dos 21 *landmarks* (pontos de articulação) fundamentais para a nossa inferência visual.

## Instruções Básicas de Execução
1. Certifique-se de ter o Python 3.8+ instalado.
2. Clone este repositório.
3. Instale as dependências executando no terminal:
   `pip install -r requirements.txt`
4. Execute o script principal:
   `python argus_vision.py`
5. Pressione a tecla **`q`** na janela do vídeo para encerrar o sistema.

## Nomes dos Integrantes
* Italo Caliari Silva - RM554758
* Pedro Henrique Muzel Santos - RM 555983
* Vitor Montemor Ismael - RM 556027
* Júlio César Ruiz Zequin - RM554676
* Danilo Gronski Wendler - RM 556602
