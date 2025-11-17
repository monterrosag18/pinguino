"""
R

Uso:
    from sound_player import player
    player.play('sonidos/intro.wav', loop=True)
    player.stop()

Implementación:
- Usa `simpleaudio` si está disponible (multiplataforma, recomendado).
- Si no está instalado y el sistema es Windows, usa `winsound` como alternativa.
- Si no hay backend, las llamadas a play/stop no harán que el programa falle,
  solo mostrarán un aviso y seguirán la ejecución.

Notas:
- Los archivos de sonido recomendados son WAV (PCM 16-bit, 44.1 kHz).
- Mantener los sonidos cortos (intro loopable, efectos cortos para pregunta/perdió).
"""

import threading
import os
import platform

try:
    import simpleaudio as sa
    _HAS_SIMPLEAUDIO = True
except Exception:
    sa = None
    _HAS_SIMPLEAUDIO = False

# Fallback para Windows si no hay simpleaudio
if not _HAS_SIMPLEAUDIO and platform.system() == "Windows":
    try:
        import winsound
        _HAS_WINSOUND = True
    except Exception:
        winsound = None
        _HAS_WINSOUND = False
else:
    winsound = None
    _HAS_WINSOUND = False


class SoundPlayer:
    """
    Clase simple para reproducir sonidos sin bloquear la UI.
    Métodos principales:
      - play(ruta, loop=False): reproduce el sonido (loop opcional)
      - stop(): detiene cualquier reproducción en loop o activa
    """

    def __init__(self):
        self._play_obj = None       # objeto PlayObject de simpleaudio
        self._thread = None         # hilo para loop
        self._stop_event = threading.Event()
        self._current_path = None

    def _safe_path(self, ruta):
        # Normaliza la ruta y verifica existencia
        if not ruta:
            return None
        path = os.path.abspath(ruta)
        if not os.path.exists(path):
            print(f"⚠️  Archivo de sonido no encontrado: {path}")
            return None
        return path

    def play(self, ruta, loop=False):
        """
        Reproduce un sonido. Si loop=True, lo repite hasta stop().
        No bloquea la entrada.
        """
        path = self._safe_path(ruta)
        if path is None:
            return

        # Si ya está sonando algo, deténgalo primero
        self.stop()

        if _HAS_SIMPLEAUDIO:
            try:
                wave_obj = sa.WaveObject.from_wave_file(path)
            except Exception as e:
                print(f"⚠️ Error al cargar WAV: {e}")
                return

            if loop:
                # Reproducir en un hilo hasta que stop() sea llamado
                self._stop_event.clear()

                def _loop_play():
                    while not self._stop_event.is_set():
                        try:
                            self._play_obj = wave_obj.play()
                            self._play_obj.wait_done()
                        except Exception:
                            break

                self._thread = threading.Thread(target=_loop_play, daemon=True)
                self._thread.start()
                self._current_path = path
            else:
                try:
                    self._play_obj = wave_obj.play()
                    self._current_path = path
                except Exception as e:
                    print(f"⚠️ Error al reproducir sonido: {e}")

        elif _HAS_WINSOUND:
            # winsound sólo en Windows, asincrónico
            try:
                flags = winsound.SND_FILENAME | winsound.SND_ASYNC
                if loop:
                    # SND_LOOP requiere SND_ASYNC según documentación
                    flags |= winsound.SND_LOOP
                winsound.PlaySound(path, flags)
                self._current_path = path
            except Exception as e:
                print(f"⚠️ Error winsound: {e}")

        else:
            # No hay backend, avisar y seguir
            print("⚠️ No hay soporte de audio disponible (instala 'simpleaudio' o ejecuta en Windows).")

    def stop(self):
        """
        Detiene cualquier reproducción en curso o loop.
        """
        # Parar loop de simpleaudio
        try:
            self._stop_event.set()
            if self._play_obj is not None:
                # PlayObject tiene stop() en simpleaudio
                try:
                    self._play_obj.stop()
                except Exception:
                    pass
            self._play_obj = None
            self._current_path = None
            # No es estricto esperar al hilo; se permite que termine solo
            self._thread = None
        except Exception:
            pass

        # Parar winsound
        if _HAS_WINSOUND:
            try:
                winsound.PlaySound(None, winsound.SND_PURGE)
            except Exception:
                try:
                    winsound.PlaySound(None, winsound.SND_ASYNC)
                except Exception:
                    pass


# Instancia global fácil de usar desde cualquier módulo
player = SoundPlayer()
