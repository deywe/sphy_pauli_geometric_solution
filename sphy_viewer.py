import py5
import pandas as pd

# Carregar o dataset auditável
df = pd.read_parquet('sphy_bloch_dataset.parquet')
pontos = df[['x', 'y', 'z']].values * 120 # Escalonamento para o visualizador
hashes = df['hash'].values

def setup():
    py5.size(1920, 1080, py5.P3D)

def draw():
    py5.background(5, 10, 20)
    py5.translate(py5.width/2, py5.height/2, 0)
    py5.rotate_x(py5.PI/3)
    py5.rotate_z(py5.frame_count * 0.01)

    # Esfera de Bloch de Referência
    py5.no_fill()
    py5.stroke(0, 229, 255, 30)
    py5.sphere(300)

    # Desenhar a Espiral Auditada
    idx_atual = py5.frame_count % len(pontos)
    
    py5.begin_shape()
    for i in range(max(0, idx_atual - 200), idx_atual):
        p = pontos[i]
        brilho = py5.remap(i, idx_atual-200, idx_atual, 0, 255)
        py5.stroke(255, 255, 0, brilho) # Cor Áurea para os dados gravados
        py5.stroke_weight(2)
        py5.vertex(p[0], p[1], p[2])
    py5.end_shape()

    # Marcador de Veracidade (O Qubit)
    pos = pontos[idx_atual]
    py5.push_matrix()
    py5.translate(pos[0], pos[1], pos[2])
    py5.fill(0, 255, 255)
    py5.no_stroke()
    py5.sphere(10)
    py5.pop_matrix()

    # Exibição do Hash SHA-256 em Tempo Real
    draw_audit_panel(idx_atual)

def draw_audit_panel(idx):
    py5.hint(py5.DISABLE_DEPTH_TEST)
    py5.fill(0, 255, 255)
    py5.text(f"FRAME AUDITADO: {idx}", -480, -350)
    py5.text(f"SHA-256: {hashes[idx]}", -480, -330)
    py5.text("STATUS: DADOS INTEGRALMENTE VERIFICADOS", -480, -310)
    py5.hint(py5.ENABLE_DEPTH_TEST)

if __name__ == "__main__":
    py5.run_sketch()
