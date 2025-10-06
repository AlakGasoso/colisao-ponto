import pygame

def colisao_ponto_circulo(ponto_x, ponto_y, circulo_x, circulo_y, circulo_raio):
    distancia = ((ponto_x - circulo_x)**2 + (ponto_y - circulo_y)**2)**0.5
    if distancia <= circulo_raio:
        return True
    return False

def colisao_ponto_retangulo(ponto_x, ponto_y, rect_x, rect_y, rect_w, rect_h):
    if rect_x <= ponto_x <= rect_x + rect_w and rect_y <= ponto_y <= rect_y + rect_h:
        return True
    return False

def inicializa():
    pygame.init()
    window = pygame.display.set_mode((640, 480), vsync=True, flags=pygame.SCALED)

    assets = {
    }

    state = {
        'circulo_pos': [100, 150],
        'circulo_raio': 10,
        'cor_circulo': (255, 0, 0),
        'circulo_clicado': False,

        'retangulo_pos': [300, 400],
        'retangulo_dimen': [100, 50],
        'cor_retangulo': (255, 0, 0),
        'retangulo_clicado': False
    }

    return window, assets, state


def desenha(window: pygame.Surface, assets, state):
    window.fill((0, 0, 0))
    
    # desenha com a cor atual armazenada no estado
    pygame.draw.circle(window, state['cor_circulo'], state['circulo_pos'], state['circulo_raio'])
    pygame.draw.rect(window, state['cor_retangulo'], pygame.Rect(state['retangulo_pos'], state['retangulo_dimen']))

    pygame.display.update()


def atualiza_estado(state):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                x, y = event.pos

                # verifica clique no círculo
                if colisao_ponto_circulo(x, y, state['circulo_pos'][0], state['circulo_pos'][1], state['circulo_raio']):
                    state['cor_circulo'] = (0, 0, 255)
                    state['circulo_clicado'] = True

                # verifica clique no retângulo
                elif colisao_ponto_retangulo(x, y, state['retangulo_pos'][0], state['retangulo_pos'][1],
                                             state['retangulo_dimen'][0], state['retangulo_dimen'][1]):
                    state['cor_retangulo'] = (0, 0, 255)
                    state['retangulo_clicado'] = True 

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                # volta para a cor padrão
                if state['circulo_clicado']:
                    state['cor_circulo'] = (255, 0, 0)
                    state['circulo_clicado'] = False
                if state['retangulo_clicado']:
                    state['cor_retangulo'] = (255, 0, 0)
                    state['retangulo_clicado'] = False 

    return True


if __name__ == '__main__':
    window, assets, state = inicializa()
    while atualiza_estado(state):
        desenha(window, assets, state)
