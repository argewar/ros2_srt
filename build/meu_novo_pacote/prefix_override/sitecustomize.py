import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/rbe-01/workspace/ros2_srt/install/meu_novo_pacote'
