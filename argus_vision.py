import cv2
import mediapipe as mp
import time

# Inicialização dos módulos do MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

# Configuração do modelo: confiança de 70% garante estabilidade em luzes variadas
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Inicialização da captura de vídeo
cap = cv2.VideoCapture(0)
p_time = 0

print("[ARGUS] Sistema de Telemetria e Visão Inicializado...")

while True:
    success, img = cap.read()
    if not success:
        print("[ERRO] Falha ao capturar o feed da câmera.")
        break

    # Espelha a imagem para o operador agir como um espelho
    img = cv2.flip(img, 1)
    
    # Converte BGR (padrão OpenCV) para RGB (padrão MediaPipe)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Processa a imagem e realiza a inferência da pose da mão
    results = hands.process(img_rgb)
    
    # Variáveis de estado do sistema
    system_status = "OPERACAO NORMAL"
    status_color = (0, 255, 0) # Verde

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Desenha as conexões da mão na tela
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # INFERÊNCIA: Contagem de dedos levantados para detectar Mão Aberta ou Fechada
            # Índices das pontas dos dedos: 8 (Indicador), 12 (Médio), 16 (Anelar), 20 (Mínimo)
            # Índices das articulações inferiores: 6, 10, 14, 18
            fingers_open = 0
            tip_ids = [8, 12, 16, 20]
            
            for tip_id in tip_ids:
                # No OpenCV, o eixo Y cresce para baixo. 
                # Se a ponta do dedo for menor (mais alta) que a articulação, o dedo está esticado.
                if hand_landmarks.landmark[tip_id].y < hand_landmarks.landmark[tip_id - 2].y:
                    fingers_open += 1
            
            # Lógica de Controle IoB
            if fingers_open == 0:
                system_status = "OVERRIDE ATIVADO: PARADA DE EMERGENCIA"
                status_color = (0, 0, 255) # Vermelho
            elif fingers_open == 4:
                system_status = "OPERACAO NORMAL: RASTREAMENTO ATIVO"
                status_color = (0, 255, 0) # Verde
            else:
                system_status = "ALERTA: GESTO NAO RECONHECIDO"
                status_color = (0, 255, 255) # Amarelo

    # Cálculo e exibição de FPS para provar tempo real
    c_time = time.time()
    fps = 1 / (c_time - p_time) if (c_time - p_time) > 0 else 0
    p_time = c_time
    
    # Interface Visual (HUD do Argus)
    cv2.putText(img, f'FPS: {int(fps)}', (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    cv2.putText(img, system_status, (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, status_color, 2)
    
    # Renderiza o frame
    cv2.imshow("Argus Telemetry - IoB Operator Interface", img)
    
    # Pressione 'q' para encerrar o sistema
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()