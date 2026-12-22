# -*- coding: utf-8 -*-
"""Idiomas (pt/en/es), ajustes do botão flutuante, atualizações e 'Combina com você'.
Injetado na página por wavefly_android.ajustar_html."""
import json

# (português, inglês, espanhol) - textos exatos da interface
DICT = [
    ("Ajuda", "Help", "Ayuda"),
    ("Sem conexão com a internet. Confira e tente de novo.", "No internet connection. Check it and try again.", "Sin conexión a internet. Revísala e inténtalo de nuevo."),
    ("⏸️ Downloads pausados. O que estava baixando volta para o começo da fila.", "⏸️ Downloads paused. What was downloading goes back to the start of the queue.", "⏸️ Descargas en pausa. Lo que se estaba descargando vuelve al principio de la cola."),
    ("⏸️ Downloads pausados. Toque em Continuar para seguir.", "⏸️ Downloads paused. Tap Resume to continue.", "⏸️ Descargas en pausa. Toca Continuar para seguir."),
    ("Sem permissão para abrir esta pasta. Permita o acesso aos arquivos nas configurações do Android e tente de novo.", "No permission to open this folder. Allow file access in the Android settings and try again.", "Sin permiso para abrir esta carpeta. Permite el acceso a los archivos en los ajustes de Android e inténtalo de nuevo."),
    ("Sem permissão para abrir esta pasta.", "No permission to open this folder.", "Sin permiso para abrir esta carpeta."),
    ("Não consegui abrir a música.", "Could not open the song.", "No pude abrir la canción."),
    ("Imagem inválida.", "Invalid image.", "Imagen no válida."),
    ("Não consegui salvar.", "Could not save.", "No pude guardar."),
    ("Baixando...", "Downloading...", "Descargando..."),
    ("Vídeos baixados em MP4 aparecem aqui.", "Videos downloaded as MP4 appear here.", "Los videos descargados en MP4 aparecen aquí."),
    ("Tudo o que o WaveFly faz, em poucas palavras.", "Everything WaveFly does, in a few words.", "Todo lo que hace WaveFly, en pocas palabras."),
    ("Transmissão ao vivo não dá para baixar", "Live streams cannot be downloaded", "Las transmisiones en vivo no se pueden descargar"),
    ("Falhou depois de várias tentativas. Use “Tentar de novo”.", "Failed after several attempts. Use “Retry”.", "Falló tras varios intentos. Usa “Reintentar”."),
    ("Tentar de novo as falhas", "Retry failed ones", "Reintentar las fallidas"),
    ("Sair da conta?", "Sign out?", "¿Cerrar sesión?"),
    ("Você vai sair da conta do YouTube neste aparelho.", "You will sign out of the YouTube account on this device.", "Vas a cerrar la sesión de YouTube en este dispositivo."),
    ("Depois disso, o app baixa sem login.", "After that, the app downloads without signing in.", "Después, la app descarga sin iniciar sesión."),
    ("Sair", "Sign out", "Salir"),
    ("Nova playlist", "New playlist", "Nueva lista"),
    ("Renomear", "Rename", "Renombrar"),
    ("Renomear playlist", "Rename playlist", "Renombrar lista"),
    ("Salvar", "Save", "Guardar"),
    ("Playlist vazia", "Empty playlist", "Lista vacía"),
    ("Playlist criada", "Playlist created", "Lista creada"),
    ("Playlist renomeada", "Playlist renamed", "Lista renombrada"),
    ("Já existe uma playlist com esse nome", "A playlist with that name already exists", "Ya existe una lista con ese nombre"),
    ("Playlist não encontrada", "Playlist not found", "Lista no encontrada"),
    ("Há downloads nesta playlist. Espere terminar para renomear.", "There are downloads in this playlist. Wait for them to finish to rename.", "Hay descargas en esta lista. Espera a que terminen para renombrar."),
    ("versão alternativa", "alternative version", "versión alternativa"),
    ("Tentar versões alternativas", "Try alternative versions", "Probar versiones alternativas"),
    ("Tentar versão alternativa", "Try alternative version", "Probar versión alternativa"),
    ("Alternativa", "Alternative", "Alternativa"),
    ("Vídeo fora do ar", "Video unavailable", "Video no disponible"),
    ("Perguntar", "Ask me", "Preguntar"),
    ("Alternativa automática", "Automatic alternative", "Alternativa automática"),
    ("Não achei uma versão alternativa parecida.", "Couldn't find a similar alternative version.", "No encontré una versión alternativa parecida."),
    ("Procurando alternativa…", "Looking for an alternative…", "Buscando alternativa…"),
    ("Versão alternativa", "Alternative version", "Versión alternativa"),
    ("Comparação do lote", "Batch comparison", "Comparación del lote"),
    ("Rápido", "Fast", "Rápido"),
    ("Normal", "Normal", "Normal"),
    ("músicas", "songs", "canciones"),
       
    ("Ajustes do modo rápido", "Fast mode settings", "Ajustes del modo rápido"),
    ("Downloads ao mesmo tempo", "Simultaneous downloads", "Descargas simultáneas"),
    ("Conversões ao mesmo tempo", "Simultaneous conversions", "Conversiones simultáneas"),
    ("Leitura leve de informações", "Light info reading", "Lectura ligera de información"),
    ("Mais simultâneas = mais rápido, mas esquenta mais o celular e aumenta o risco de bloqueio do YouTube. Se bloquear, o freio automático volta ao ritmo normal.", "More at once = faster, but the phone gets hotter and YouTube may block more easily. If it blocks, the automatic brake returns to normal pace.", "Más a la vez = más rápido, pero el teléfono se calienta más y YouTube puede bloquear. Si bloquea, el freno automático vuelve al ritmo normal."),
    
    
    
    ("Padrão", "Default", "Predeterminado"), ("Fita", "Tape", "Cinta"), ("Fone", "Headphones", "Auriculares"), ("Nota", "Note", "Nota"),
    ("Tempo médio por música", "Average time per song", "Tiempo medio por canción"),
    ("Contagem", "Count", "Recuento"),
    ("Aparelho", "Device", "Dispositivo"),
    ("Registro", "Log", "Registro"),
    ("Vale para downloads em MP3: baixa e converte várias músicas ao mesmo tempo (você escolhe quantas), com esperas curtas, e grava título e capa direto no arquivo. Se o YouTube bloquear, volta sozinho ao ritmo normal.", "Applies to MP3 downloads: downloads and converts several songs at once (you choose how many), with short waits, and writes title and cover straight into the file. If YouTube blocks, it returns to the normal pace by itself.", "Vale para descargas en MP3: descarga y convierte varias canciones a la vez (tú eliges cuántas), con esperas cortas, y escribe título y portada en el archivo. Si YouTube bloquea, vuelve solo al ritmo normal."),
    
    
    
    
    
    
    ("Carregar mais", "Load more", "Cargar más"),
    ("Carregando…", "Loading…", "Cargando…"),
    ("Só áudio", "Audio only", "Solo audio"),
    ("Ver vídeo", "Show video", "Ver vídeo"),
    ("Baixar todas", "Download all", "Descargar todas"),
    ("Selecionar", "Select", "Seleccionar"),
    ("Cancelar seleção", "Cancel selection", "Cancelar selección"),
    ("Selecionar tudo", "Select all", "Seleccionar todo"),
    ("Remover", "Remove", "Quitar"),
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    ("Baixar", "Download", "Descargar"), ("Buscar", "Search", "Buscar"), ("Biblioteca", "Library", "Biblioteca"),
    ("Cole links do YouTube para gerenciar seus downloads.", "Paste YouTube links to manage your downloads.", "Pega enlaces de YouTube para gestionar tus descargas."),
    ("Para organizar suas músicas, precisamos de acesso à pasta de destino.", "To organize your music, we need access to the destination folder.", "Para organizar tu música, necesitamos acceso a la carpeta de destino."),
    ("[Escolher Pasta]", "[Choose folder]", "[Elegir carpeta]"),
    ("Permita o acesso aos arquivos quando o Android pedir.", "Allow file access when Android asks.", "Permite el acceso a los archivos cuando Android lo pida."),
    ("Bem-vindo ao WaveFly YT! As músicas serão salvas em", "Welcome to WaveFly YT! Music will be saved to", "¡Bienvenido a WaveFly YT! La música se guardará en"),
    ("Alterar pasta", "Change folder", "Cambiar carpeta"), ("Entendi", "Got it", "Entendido"),
    ("Cole os links aqui...", "Paste links here...", "Pega los enlaces aquí..."),
    ("Nenhum link", "No links", "Ningún enlace"), ("Colar", "Paste", "Pegar"), ("Limpar", "Clear", "Limpiar"),
    ("Alterar ›", "Change ›", "Cambiar ›"), ("Fila", "Queue", "Cola"), ("Baixando Fila", "Downloading queue", "Descargando cola"),
    ("Baixando", "Downloading", "Descargando"), ("Concluído", "Done", "Completado"),
    ("Cancelar tudo", "Cancel all", "Cancelar todo"), ("Limpar concluídos", "Clear completed", "Limpiar completados"),
    ("Concluídas", "Completed", "Completadas"),
    ("Pesquise faixas, confira visualizações e o tamanho estimado.", "Search tracks, check views and the estimated size.", "Busca canciones, mira las visualizaciones y el tamaño estimado."),
    ("Músicas", "Music", "Música"), ("Playlists", "Playlists", "Listas"), ("Vídeos", "Videos", "Vídeos"), ("Repetidas", "Duplicates", "Repetidas"), ("Puladas", "Skipped", "Omitidas"),
    ("Nome da música ou artista", "Song or artist name", "Nombre de la canción o artista"),
    ("Pular", "Skip", "Omitir"), ("Manter as duas", "Keep both", "Mantener ambas"), ("Substituir", "Replace", "Reemplazar"),
    ("Cancelar tudo", "Cancel all", "Cancelar todo"), ("Já existe nas Soltas", "Already exists in Loose songs", "Ya existe en Sueltas"),
    ("Já existe na playlist", "Already in the playlist", "Ya está en la playlist"),
    ("novo · já existente", "new · existing", "nuevo · existente"), ("igual", "same", "igual"), ("diferente", "different", "diferente"),
    ("Mover / Copiar", "Move / Copy", "Mover / Copiar"), ("Mover", "Move", "Mover"), ("Copiar", "Copy", "Copiar"),
    ("Mover para…", "Move to…", "Mover a…"), ("Nova playlist…", "New playlist…", "Nueva playlist…"), ("Criar", "Create", "Crear"),
    ("Soltas (raiz)", "Loose files (root)", "Sueltas (raíz)"), ("Digite o nome da playlist", "Type the playlist name", "Escribe el nombre de la playlist"),
    ("Nenhuma outra playlist. Crie uma abaixo.", "No other playlist. Create one below.", "No hay otra playlist. Crea una abajo."),
    ("Nome de playlist inválido", "Invalid playlist name", "Nombre de playlist no válido"),
    ("Tocar em aleatório", "Play shuffled", "Reproducir en aleatorio"), ("Tocar todas em aleatório", "Play all shuffled", "Reproducir todas en aleatorio"),
    ("Nenhuma música para tocar", "No songs to play", "Ninguna canción para reproducir"),
    ("Nada com esse nome. Confira a digitação.", "Nothing with that name. Check the spelling.", "Nada con ese nombre. Revisa la escritura."),
    ("Ver lista", "View list", "Ver lista"), ("Filtrar músicas...", "Filter music...", "Filtrar música..."),
    ("Filtrar vídeos...", "Filter videos...", "Filtrar vídeos..."), ("Mostrar vídeos", "Show videos", "Mostrar vídeos"),
    ("(prioriza músicas)", "(music first)", "(prioriza música)"),
    ("Procura cópias exatas e faixas parecidas na pasta atual para otimizar espaço.", "Finds exact copies and similar tracks in the current folder to save space.", "Busca copias exactas y canciones parecidas en la carpeta actual para ahorrar espacio."),
    ("Procurar repetidas", "Find duplicates", "Buscar repetidas"), ("Apagar", "Delete", "Borrar"), ("Apagar marcadas", "Delete selected", "Borrar marcadas"),
    ("Anterior", "Previous", "Anterior"), ("Próxima", "Next", "Siguiente"), ("Tocar", "Play", "Reproducir"),
    ("Voltar 10 segundos", "Back 10 seconds", "Retroceder 10 segundos"), ("Avançar 10 segundos", "Forward 10 seconds", "Avanzar 10 segundos"),
    ("Fechar", "Close", "Cerrar"), ("Tela cheia", "Full screen", "Pantalla completa"), ("Volume", "Volume", "Volumen"),
    ("Limpar busca", "Clear search", "Borrar búsqueda"), ("Ajustes", "Settings", "Ajustes"),
    ("Ajustes e Qualidade", "Settings and Quality", "Ajustes y calidad"), ("Concluir", "Done", "Listo"),
    ("Formato e Qualidade", "Format and Quality", "Formato y calidad"),
    ("M4A / Opus (Original Bruto)", "M4A / Opus (Raw original)", "M4A / Opus (Original sin procesar)"),
    ("Vídeo MP4", "MP4 Video", "Vídeo MP4"), ("Resolução do Vídeo", "Video resolution", "Resolución del vídeo"),
    ("Salvar na Pasta", "Save to folder", "Guardar en carpeta"), ("Pasta", "Folder", "Carpeta"),
    ("Organização de Playlists", "Playlist organization", "Organización de listas"),
    ("Converter p/ MP3", "Convert to MP3", "Convertir a MP3"),
    ("Subpasta própria", "Own subfolder", "Subcarpeta propia"), ("Tudo na pasta principal", "All in main folder", "Todo en la carpeta principal"),
    ("MP3 Universal. Ótima qualidade com compatibilidade garantida em qualquer aparelho, som automotivo ou pendrive.", "Universal MP3. Great quality that works on any device, car stereo or flash drive.", "MP3 universal. Gran calidad compatible con cualquier dispositivo, coche o memoria USB."),
    ("M4A ou Opus (Original Bruto). Download rápido e leve direto do YouTube sem conversão.", "M4A or Opus (raw original). Fast, light download straight from YouTube with no conversion.", "M4A u Opus (original sin procesar). Descarga rápida y ligera directo de YouTube sin conversión."),
    ("Vídeo completo em formato MP4 com excelente qualidade de som e imagem.", "Full video in MP4 with excellent sound and picture quality.", "Vídeo completo en MP4 con excelente calidad de sonido e imagen."),    ("Escolher pasta de destino", "Choose destination folder", "Elegir carpeta de destino"), ("Criar pasta", "New folder", "Crear carpeta"),
    ("Usar esta pasta", "Use this folder", "Usar esta carpeta"), ("‹ Voltar", "‹ Back", "‹ Volver"), ("Voltar", "Back", "Volver"),
    ("‹ Voltar às pastas", "‹ Back to folders", "‹ Volver a las carpetas"),
    ("Nome da nova pasta", "New folder name", "Nombre de la nueva carpeta"), ("Nome da playlist", "Playlist name", "Nombre de la lista"),
    ("Cancelar", "Cancel", "Cancelar"), ("Confirmar", "Confirm", "Confirmar"), ("Remover", "Remove", "Quitar"),
    ("Forçar", "Force", "Forzar"), ("Tentar de novo", "Try again", "Reintentar"),
    ("Cancelada", "Cancelled", "Cancelada"), ("Na fila", "Queued", "En cola"),
    ("Já existe na pasta (será ignorado)", "Already in the folder (will be skipped)", "Ya está en la carpeta (se omitirá)"),
    ("Já existe na pasta", "Already in the folder", "Ya está en la carpeta"),
    ("Já existe na subpasta · duplicada ignorada", "Already in the subfolder · duplicate skipped", "Ya está en la subcarpeta · duplicada omitida"),
    ("Já existe na pasta · marcada como duplicada", "Already in the folder · marked as duplicate", "Ya está en la carpeta · marcada como duplicada"),
    ("Já está na pasta", "Already in the folder", "Ya está en la carpeta"),
    ("Link do YouTube", "YouTube link", "Enlace de YouTube"), ("Mostrar mais", "Show more", "Mostrar más"), ("Recolher", "Collapse", "Contraer"),
    ("Ouvir prévia", "Preview", "Escuchar vista previa"), ("Link não reconhecido. Confira se ele está correto.", "Link not recognized. Check that it is correct.", "Enlace no reconocido. Comprueba que sea correcto."),
    ("Vídeo indisponível (privado, removido ou bloqueado).", "Video unavailable (private, removed or blocked).", "Vídeo no disponible (privado, eliminado o bloqueado)."),
    ("Bloqueado por direitos autorais ou pela região.", "Blocked for copyright or by region.", "Bloqueado por derechos de autor o por la región."),
    ("Vídeo com restrição de idade: não dá para baixar.", "Age-restricted video: cannot be downloaded.", "Vídeo con restricción de edad: no se puede descargar."),
    ("Título indisponível", "Title unavailable", "Título no disponible"),
    ("Carregando...", "Loading...", "Cargando..."), ("Carregando itens...", "Loading items...", "Cargando elementos..."),
    ("Pesquisando...", "Searching...", "Buscando..."), ("Abrindo playlist...", "Opening playlist...", "Abriendo lista..."),
    ("Processando links...", "Processing links...", "Procesando enlaces..."),
    ("Nenhum resultado.", "No results.", "Sin resultados."), ("Playlist vazia.", "Empty playlist.", "Lista vacía."),
    ("Nenhum arquivo encontrado.", "No files found.", "No se encontraron archivos."),
    ("Nenhuma playlist ainda.", "No playlists yet.", "Aún no hay listas."),
    ("Baixe uma playlist na aba Baixar ou toque em Nova playlist.", "Download a playlist in the Download tab or tap New playlist.", "Descarga una lista en la pestaña Descargar o toca Nueva lista."),
    ("Nenhuma repetida encontrada.", "No duplicates found.", "No se encontraron repetidas."),
    ("Nenhum vídeo MP4 encontrado nesta pasta.", "No MP4 video found in this folder.", "No se encontró ningún vídeo MP4 en esta carpeta."),
    ("Pesquise por música ou artista.", "Search for a song or artist.", "Busca una canción o artista."), ("Pesquise por playlist.", "Search for a playlist.", "Busca una lista."),
    ("Arquivos Soltos na Raiz", "Loose files in the root", "Archivos sueltos en la raíz"),
    ("Cópias Exatas", "Exact copies", "Copias exactas"), ("Parecidas", "Similar", "Parecidas"),
    ("Nada novo", "Nothing new", "Nada nuevo"), ("Nada novo para baixar", "Nothing new to download", "Nada nuevo que descargar"),
    ("Pasta criada", "Folder created", "Carpeta creada"), ("Nenhum link copiado.", "No link copied.", "Ningún enlace copiado."),
    ("Link copiado colado", "Copied link pasted", "Enlace copiado pegado"),
    ("Cole pelo menos um link do YouTube", "Paste at least one YouTube link", "Pega al menos un enlace de YouTube"),
    ("Aguarde o carregamento da playlist.", "Wait for the playlist to load.", "Espera a que cargue la lista."),    ("Não consegui reproduzir este arquivo", "I couldn't play this file", "No pude reproducir este archivo"),
    ("Digite pelo menos 3 letras", "Type at least 3 letters", "Escribe al menos 3 letras"),
    ("Itens já existentes foram ignorados.", "Items that already exist were skipped.", "Se omitieron los elementos que ya existen."),
    ("Não foi possível abrir a playlist", "Could not open the playlist", "No se pudo abrir la lista"),
    ("Playlist vazia ou privada", "Empty or private playlist", "Lista vacía o privada"),
    ("Vídeo", "Video", "Vídeo"), ("Música", "Music", "Música"), ("Contém vídeo", "Contains video", "Contiene vídeo"),
    ("Selecionar todos", "Select all", "Seleccionar todos"), ("Selecionar todas", "Select all", "Seleccionar todas"),
    ("Desmarcar todos", "Deselect all", "Deseleccionar todos"), ("Desmarcar todas", "Deselect all", "Deseleccionar todas"),
    ("Selecionar visíveis", "Select visible", "Seleccionar visibles"), ("Baixar visíveis", "Download visible", "Descargar visibles"),
    ("Assistir", "Watch", "Ver"), ("Ouvir", "Listen", "Escuchar"), ("Abrir", "Open", "Abrir"),
    ("tudo", "all", "todo"), ("e interromper os downloads?", "and stop the downloads?", "e interrumpir las descargas?"),
    ("arquivos marcados?", "marked files?", "archivos marcados?"), ("arquivo do aparelho?", "file from the device?", "archivo del dispositivo?"),
    ("arquivos do aparelho?", "files from the device?", "archivos del dispositivo?"), ("pasta inteira, com todos os arquivos dentro?", "entire folder, with all the files inside?", "carpeta entera, con todos los archivos dentro?"), ("pastas inteiras, com todos os arquivos dentro?", "entire folders, with all the files inside?", "carpetas enteras, con todos los archivos dentro?"),
    ("Remover as", "Remove the", "Quitar las"), ("músicas da seleção?", "songs from the selection?", "canciones de la selección?"),
    ("Preparando…", "Preparing…", "Preparando…"), ("Lendo título…", "Reading title…", "Leyendo título…"),
    ("Baixando…", "Downloading…", "Descargando…"), ("Cancelando…", "Cancelling…", "Cancelando…"),
    ("convertendo…", "converting…", "convirtiendo…"), ("juntando…", "merging…", "uniendo…"),
    ("YouTube bloqueou temporariamente (confirmação necessária)", "YouTube temporarily blocked this (confirmation required)", "YouTube lo bloqueó temporalmente (se requiere confirmación)"),
    # novos
    ("Idioma", "Language", "Idioma"), 
    
    
    ("Atualizações", "Updates", "Actualizaciones"), ("Procurar atualizações", "Check for updates", "Buscar actualizaciones"),
    
     ("Adicionada", "Added", "Añadida"),
    
    ("Não mostrar este aviso novamente", "Don't show this notice again", "No mostrar este aviso de nuevo"),
    ("Como usar", "How to use", "Cómo usar"),
    ("Pausar tudo", "Pause all", "Pausar todo"), ("Continuar", "Resume", "Continuar"),
    ("Downloads pausados.", "Downloads paused.", "Descargas en pausa."), ("Registro copiado", "Log copied", "Registro copiado"),
    ("Informações", "Info", "Información"), ("Conversão", "Conversion", "Conversión"), ("Espera", "Wait", "Espera"),
    ("Músicas por hora", "Songs per hour", "Canciones por hora"), ("Link inválido · não dá para baixar", "Invalid link · can't be downloaded", "Enlace no válido · no se puede descargar"), ("Vídeo inexistente ou indisponível · não dá para baixar", "Video doesn't exist or is unavailable · can't be downloaded", "El video no existe o no está disponible · no se puede descargar"), ("Relatório copiado", "Report copied", "Informe copiado"), ("Limpar o registro? Isso não pode ser desfeito.", "Clear the log? This can't be undone.", "¿Borrar el registro? No se puede deshacer."),      ("Copiar tudo", "Copy all", "Copiar todo"),  ("Sempre", "Always", "Siempre"), ("Músicas longas", "Long songs", "Canciones largas"), ("Baixar até (minutos)", "Download up to (minutes)", "Descargar hasta (minutos)"), ("Músicas em MP3 acima do limite (com 3 minutos de margem) são puladas e aparecem como “Longa demais”. “Sempre” baixa qualquer duração. As curtas são baixadas primeiro.", "MP3 songs above the limit (with a 3-minute margin) are skipped and shown as “Too long”. “Always” downloads any length. Short ones are downloaded first.", "Las canciones MP3 por encima del límite (con 3 minutos de margen) se omiten y aparecen como “Demasiado larga”. “Siempre” descarga cualquier duración. Las cortas se descargan primero."), ("Economia", "Economy", "Economía"), ("Equilibrado", "Balanced", "Equilibrado"), ("Personalizado", "Custom", "Personalizado"), ("Mais simultâneas = mais rápido, mas esquenta mais o celular e aumenta o risco de bloqueio do YouTube. Se bloquear, o freio automático volta ao ritmo normal. Downloads: o limite é o YouTube (bloqueio). Conversões: o limite é o processador do celular.", "More at once = faster, but the phone gets hotter and YouTube may block more easily. If it blocks, the automatic brake returns to normal pace. Downloads: the limit is YouTube (blocking). Conversions: the limit is the phone processor.", "Más a la vez = más rápido, pero el teléfono se calienta más y YouTube puede bloquear. Si bloquea, el freno automático vuelve al ritmo normal. Descargas: el límite es YouTube (bloqueo). Conversiones: el límite es el procesador del teléfono."), ("Predefinições", "Presets", "Preajustes"), ("Condições para baixar", "Download conditions", "Condiciones para descargar"), ("Só no Wi-Fi", "Wi-Fi only", "Solo con Wi-Fi"), ("Só carregando", "Only while charging", "Solo cargando"), ("Bateria mínima", "Minimum battery", "Batería mínima"), ("Desl.", "Off", "Apag."), ("Se uma condição não for atendida, o app não inicia novas músicas e avisa o motivo; o que já está baixando termina. Volta sozinho quando a condição for atendida. Com o carregador conectado, a bateria mínima não vale. Bateria mínima 0% = desligada.", "If a condition isn't met, the app doesn't start new songs and tells you why; what is already downloading finishes. It resumes by itself when the condition is met. With the charger connected, the minimum battery doesn't apply. Minimum battery 0% = off.", "Si no se cumple una condición, la app no inicia canciones nuevas y avisa el motivo; lo que ya se está descargando termina. Continúa solo cuando se cumpla. Con el cargador conectado, la batería mínima no se aplica. Batería mínima 0% = desactivada."), ("Aguardando Wi-Fi…", "Waiting for Wi-Fi…", "Esperando Wi-Fi…"), ("Aguardando o carregador…", "Waiting for the charger…", "Esperando el cargador…"), ("Último lote", "Last batch", "Último lote"), ("Fila (detalhe)", "Queue (details)", "Cola (detalle)"), ("Temperatura", "Temperature", "Temperatura"), ("térmico", "thermal", "térmico"), ("Duração", "Duration", "Duración"), ("Estado térmico (máx.)", "Thermal state (max)", "Estado térmico (máx.)"), ("Configuração", "Setting", "Configuración"), ("rápido", "fast", "rápido"), ("normal", "normal", "normal"), ("Sem lotes ainda.", "No batches yet.", "Aún no hay lotes."), ("Fila vazia.", "Queue empty.", "Cola vacía."), ("Player e notificação", "Player and notification", "Reproductor y notificación"), ("Pulo dos botões (segundos)", "Button skip (seconds)", "Salto de los botones (segundos)"), ("Capa na notificação", "Cover in notification", "Portada en la notificación"), ("Esquerda", "Left", "Izquierda"), ("Direita", "Right", "Derecha"), ("Ao fundo", "Background", "De fondo"), ("Sistema", "System", "Sistema"), ("⏮ volta ao início da música se ela já passou de 3 segundos; um segundo toque vai para a anterior. Músicas com 10 minutos ou mais continuam de onde pararam.", "⏮ restarts the song if it is past 3 seconds; a second tap goes to the previous one. Songs of 10 minutes or more resume where they stopped.", "⏮ reinicia la canción si pasaron más de 3 segundos; un segundo toque va a la anterior. Las canciones de 10 minutos o más continúan donde se detuvieron."), ("Ordem: padrão", "Order: default", "Orden: predeterminado"), ("Mais recentes primeiro", "Newest first", "Más recientes primero"), ("Mais antigas primeiro", "Oldest first", "Más antiguas primero"), ("Nome A–Z", "Name A–Z", "Nombre A–Z"), ("Nome Z–A", "Name Z–A", "Nombre Z–A"), ("Mais longas primeiro", "Longest first", "Más largas primero"), ("Mais curtas primeiro", "Shortest first", "Más cortas primero"), ("Maiores primeiro", "Largest first", "Más grandes primero"), ("Menores primeiro", "Smallest first", "Más pequeños primero"), ("Editar", "Edit", "Editar"), ("Editar música", "Edit song", "Editar canción"), ("O nome do arquivo muda junto com o título.", "The file name changes along with the title.", "El nombre del archivo cambia junto con el título."), ("Título", "Title", "Título"), ("Artista", "Artist", "Artista"), ("Capa", "Cover", "Portada"), ("Escolher imagem", "Choose image", "Elegir imagen"), ("Remover capa", "Remove cover", "Quitar portada"), ("Salvar", "Save", "Guardar"), ("Música atualizada.", "Song updated.", "Canción actualizada."), ("Escreva o título.", "Write the title.", "Escribe el título."), ("Só dá para editar MP3 e M4A.", "Only MP3 and M4A can be edited.", "Solo se pueden editar MP3 y M4A."), ("Mediana (total)", "Median (total)", "Mediana (total)"), ("Cliente do YouTube", "YouTube client", "Cliente de YouTube"), ("Para testar qual bloqueia menos: baixe umas 15 músicas com cada opção e compare os relatórios. “Padrão” deixa o yt-dlp escolher. Se uma opção falhar muito, volte para Padrão.", "To test which one blocks less: download about 15 songs with each option and compare the reports. “Default” lets yt-dlp choose. If an option fails a lot, go back to Default.", "Para probar cuál bloquea menos: descarga unas 15 canciones con cada opción y compara los informes. “Predeterminado” deja que yt-dlp elija. Si una opción falla mucho, vuelve a Predeterminado."), ("tv", "tv", "tv"), ("web_embedded", "web_embedded", "web_embedded"), ("android_vr", "android_vr", "android_vr"), ("mweb", "mweb", "mweb"), ("Mediana (conversão)", "Median (conversion)", "Mediana (conversión)"), ("Amostra", "Sample", "Muestra"),
    ("Sem medidas ainda. Baixe algumas músicas.", "No measurements yet. Download a few songs.", "Aún sin mediciones. Descarga algunas canciones."),
    ("Falhas", "Failures", "Fallos"), ("Bateria", "Battery", "Batería"), ("Memória do app", "App memory", "Memoria de la app"),
    ("Rede", "Network", "Red"), ("Sem eventos.", "No events.", "Sin eventos."), ("Desenvolvedor", "Developer", "Desarrollador"),
     ("Painel do desenvolvedor", "Developer panel", "Panel de desarrollador"),
    ("Download mais rápido", "Faster download", "Descarga más rápida"), ("Copiar registro", "Copy log", "Copiar registro"),
    ("Anterior", "Previous", "Anterior"), ("Ouvir", "Listen", "Escuchar"),
    ("Transmissão ao vivo: não dá para baixar", "Live stream: it can't be downloaded", "Transmisión en vivo: no se puede descargar"),
    ("Remover", "Remove", "Quitar"),
]

# padrões com números: (regex em português, inglês, espanhol)
PADROES = [
    (r"^♻️ Fila restaurada automaticamente com (\d+) link\(s\)\. Continuando de onde parou\.$", "♻️ Queue restored automatically with $1 link(s). Continuing where it left off.", "♻️ Cola restaurada automáticamente con $1 enlace(s). Continúa donde se quedó."),
    (r"^Bateria baixa \((\d+)%\)\. Conecte o carregador\.$", "Low battery ($1%). Plug in the charger.", "Batería baja ($1%). Conecta el cargador."),
    (r"^Longa demais \((\d+) min\)\. Limite: (\d+) min\. Mude em Desenvolvedor › Músicas longas\.$", "Too long ($1 min). Limit: $2 min. Change it in Developer › Long songs.", "Demasiado larga ($1 min). Límite: $2 min. Cámbialo en Desarrollador › Canciones largas."),
    (r"^Tentando de novo \((\d+)/(\d+)\)$", "Trying again ($1/$2)", "Reintentando ($1/$2)"),
    (r"^em (\d+) s$", "in $1 s", "en $1 s"),
    (r"^⏸️ Pausando um pouco para o YouTube esfriar \((\d+:\d+)\)\. A fila continua em seguida\.$", "⏸️ Pausing for a moment to let YouTube cool down ($1). The queue continues right after.", "⏸️ Pausa breve para que YouTube se enfríe ($1). La cola continúa enseguida."),
    (r"^Aguardando o YouTube esfriar \((\d+:\d+)\)$", "Waiting for YouTube to cool down ($1)", "Esperando a que YouTube se enfríe ($1)"),
    (r"^☕ Pausa de (\d+) s para estabilidade\. Faltam (\d+) itens\.$", "☕ $1 s break for stability. $2 items left.", "☕ Pausa de $1 s por estabilidad. Faltan $2 elementos."),
    (r"^Erro interno: (.*)$", "Internal error: $1", "Error interno: $1"),
    (r"^Mostrando (\d+) de (\d+) · role para ver mais$", "Showing $1 of $2 · scroll to see more", "Mostrando $1 de $2 · desplázate para ver más"),
    (r"^(\d+) adicionados? à fila$", "$1 added to the queue", "$1 añadido(s) a la cola"),
    (r"^(\d+) adicionados?$", "$1 added", "$1 añadido(s)"),
    (r"^(\d+) já (?:estão|está) na fila$", "$1 already in the queue", "$1 ya en la cola"),
    (r"^(\d+) já (?:existem|existe) na pasta$", "$1 already in the folder", "$1 ya en la carpeta"),
    (r"^(\d+) já existem? na subpasta$", "$1 already in the subfolder", "$1 ya en la subcarpeta"),
    (r"^(\d+) duplicados marcados$", "$1 duplicates marked", "$1 duplicados marcados"),
    (r"^(\d+) repetidos? ignorados?$", "$1 duplicate(s) skipped", "$1 repetido(s) omitido(s)"),
    (r"^(\d+) ignorados?$", "$1 skipped", "$1 omitido(s)"),
    (r"^(\d+) puladas?$", "$1 skipped", "$1 omitidas"),
    (r"^(\d+) playlists?$", "$1 playlist(s)", "$1 lista(s)"),
    (r'^Já existe em "(.+)"$', 'Already exists in "$1"', 'Ya existe en "$1"'),
    (r"^Fazer o mesmo com os próximos \((\d+)\)$", "Do the same for the next ($1)", "Hacer lo mismo con los siguientes ($1)"),
    (r"^(\d+) copiadas?$", "$1 copied", "$1 copiadas"), (r"^(\d+) movidas?$", "$1 moved", "$1 movidas"),
    (r"^(\d+) ignoradas?$", "$1 skipped", "$1 omitidas"), (r"^(\d+) falhas?$", "$1 failed", "$1 fallos"),
    (r"^(\d+) músicas? selecionadas?$", "$1 song(s) selected", "$1 canción(es) seleccionada(s)"),
    (r"^(\d+) itens$", "$1 items", "$1 elementos"),
    (r"^(\d+) apagados$", "$1 deleted", "$1 borrados"), (r"^(\d+) pastas?$", "$1 folder(s)", "$1 carpeta(s)"),
    (r"^(\d+) selecionad[oa]s?$", "$1 selected", "$1 seleccionado(s)"),
    (r"^(\d+) de (\d+) selecionados$", "$1 of $2 selected", "$1 de $2 seleccionados"),
    (r"^(\d+) itens?$", "$1 item(s)", "$1 elemento(s)"),
    (r"^(\d+) arquivos?$", "$1 file(s)", "$1 archivo(s)"),
    (r"^(\d+) músicas mantidas na seleção\.$", "$1 songs kept in the selection.", "$1 canciones mantenidas en la selección."),
    (r"^Fila \((\d+)\)$", "Queue ($1)", "Cola ($1)"),
    (r"^Concluídas \((\d+)\)$", "Completed ($1)", "Completadas ($1)"),
    (r"^Baixar (\d+)(.*)$", "Download $1$2", "Descargar $1$2"),
    (r"^Baixando (\d+) arquivos\.\.\.$", "Downloading $1 files...", "Descargando $1 archivos..."),    (r"^Ver mais \((\d+)\)$", "See more ($1)", "Ver más ($1)"),
    (r"^Falhou: (.*)$", "Failed: $1", "Falló: $1"),
    (r"^faltam ~(.*)$", "~$1 left", "faltan ~$1"),
    (r"^~(.*) est\.$", "~$1 est.", "~$1 est."),
    (r"^([\d.]+) views$", "$1 views", "$1 visualizaciones"),
    (r"^Estimativa: ~(.*)$", "Estimate: ~$1", "Estimación: ~$1"),
    (r"^Salvando em: (.*)$", "Saving to: $1", "Guardando en: $1"),
    (r"^(\d+) de (\d+)$", "$1 of $2", "$1 de $2"),
    (r"^(.*) selecionados? \((.*)\)$", "$1 selected ($2)", "$1 seleccionado(s) ($2)"),
    (r"^Lendo(.*)$", "Reading$1", "Leyendo$1"),
]

CSS = """<style id="wf-ui-css">
/* textos mais longos (inglês/espanhol): os botões quebram a linha em vez de estourar */
html body button,html body .tabs a,html body .chip{overflow-wrap:anywhere;min-width:0}
html body .sg button{min-width:0;white-space:normal;line-height:1.15}
html body .tabs a{min-width:0;padding-left:4px;padding-right:4px;white-space:normal;overflow-wrap:normal;word-break:normal;line-height:1.1;text-align:center}
html[lang="es"] body .tabs a{font-size:13px;letter-spacing:-.2px}
.wfrow{display:flex;align-items:center;justify-content:space-between;gap:12px}
.wfrow .wft{min-width:0;font-weight:600}
.wfsw{position:relative;flex:none;width:52px;height:30px}
.wfsw input{opacity:0;position:absolute;inset:0;width:100%;height:100%;margin:0;z-index:2}
.wfsw i{position:absolute;inset:0;border-radius:30px;background:rgba(127,110,90,.45);transition:.2s;box-shadow:inset 0 2px 4px rgba(0,0,0,.25)}
.wfsw i:after{content:"";position:absolute;left:3px;top:3px;width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 2px 4px rgba(0,0,0,.35);transition:.2s}
.wfsw input:checked+i{background:#d9692a}
.wfsw input:checked+i:after{transform:translateX(22px)}
.wfmodal{position:fixed;inset:0;z-index:99999;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center;padding:24px}
.wfmodal .wfcard{background:#f3e6cc;color:#3b2314;border-radius:20px;padding:20px 20px 18px;max-width:420px;width:100%;box-shadow:0 12px 40px rgba(0,0,0,.45)}
.wfmodal h3{margin:0 0 8px;font-size:19px}
.wfmodal p{margin:8px 0;font-size:14.5px;line-height:1.4}
.wfmodal label{display:flex;gap:10px;align-items:center;margin:14px 0 4px;font-size:14px}
.wfmodal label input{width:20px;height:20px;flex:none}
.wfmodal .wfok{display:block;margin:12px auto 0;min-width:60%}
#md{z-index:100000!important}
#wfhelp{position:fixed;inset:0;z-index:99998;background:var(--bg);color:var(--fg);overflow-y:auto;padding:max(16px,env(safe-area-inset-top)) 16px 40px;-webkit-overflow-scrolling:touch}
#wfhelp .wfbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}
#wfhelp h2{margin:0;font-size:20px}
#wfhelp .wfhi{margin:0 0 12px;font-size:14px;opacity:.85}
#wfhelp details{background:var(--cd);border:1px solid var(--ln);border-radius:14px;margin:10px 0}
#wfhelp summary{cursor:pointer;list-style:none;padding:14px;font-weight:800;font-size:16px;min-height:48px;display:flex;align-items:center;gap:8px}
#wfhelp summary::-webkit-details-marker{display:none}
#wfhelp summary::before{content:"▸";color:var(--at)}
#wfhelp details[open]>summary::before{content:"▾"}
#wfhelp .wfhb{padding:0 14px 12px;font-size:14.5px;line-height:1.5}
#wfhelp .wfhb p{margin:0 0 8px}
#wfhelp .wfhb ul{margin:0 0 8px;padding-left:20px}
#wfhelp .wfhb li{margin:3px 0}
#wfhelp .t{color:var(--at)!important;font-weight:800;font-size:15px}
.wfhq{width:34px;height:34px;border-radius:50%;border:2px solid var(--ln);background:var(--sf);color:var(--fg);font-weight:800;font-size:17px;line-height:1;display:grid;place-items:center;padding:0}
#wfdev{position:fixed;inset:0;z-index:99998;background:var(--bg);color:var(--fg);overflow-y:auto;padding:16px 16px 40px;-webkit-overflow-scrolling:touch}
#wfdev h2{margin:0 0 4px;font-size:20px}
#wfdev .wfbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
#wfdev .wfcx{background:var(--cd);border:1px solid var(--ln);border-radius:14px;padding:12px 14px;margin:10px 0}
#wfdev .wfcx h3{margin:0 0 8px;font-size:14px;text-transform:uppercase;letter-spacing:.04em;color:var(--fg);opacity:1}
#wfdev .wfbar .t,#wfdev .t{color:var(--at)!important;font-weight:800;font-size:15px}
#wfdev .note,#wfdev .wfcx p{color:var(--fg)!important;opacity:.9!important}
#wfdev .wfbtns button{color:var(--fg)!important;background:var(--sf)!important;font-weight:800;border-radius:12px;padding:10px}
#wfdev table{width:100%;border-collapse:collapse;font-size:14px}
#wfdev td{padding:3px 0}#wfdev td:last-child{text-align:right;font-weight:700}
#wfdev .wflog{font:11.5px/1.35 monospace;max-height:320px;overflow-y:auto;background:var(--sf);color:var(--fg);border-radius:10px;padding:8px;white-space:pre-wrap;overflow-wrap:anywhere;-webkit-user-select:text;user-select:text}
#wfdev .wfrow{display:flex;flex-direction:column;align-items:flex-start;gap:6px;margin:10px 0}
#wfdev .wfrow .wfsw{align-self:flex-start}
#wfdev .wfseg{display:flex;gap:6px;width:100%}
#wfdev .wfseg button{flex:1;height:38px;border-radius:10px;border:2px solid var(--ln)!important;background:var(--sf)!important;color:var(--fg)!important;font-weight:800;box-shadow:none!important}
#wfdev .wfstep{display:flex;align-items:center;gap:10px}
#wfdev .wfstep button{width:38px;height:38px;border-radius:10px;border:2px solid var(--ln)!important;background:var(--sf)!important;color:var(--fg)!important;font-weight:800;font-size:20px;box-shadow:none!important}
#wfdev .wfstep b{min-width:48px;text-align:center;color:var(--fg)}
#wfdev .wfq{font-size:12px;line-height:1.5;color:var(--fg);overflow-x:auto}
#wfdev .wfq div{border-bottom:1px solid var(--ln);padding:4px 0}
#wfdev .wfseg.wrap{flex-wrap:wrap}
#wfdev #wfpre button,#wfdev #wfcp2 button{font-size:12px;padding:0 2px;min-width:0;white-space:nowrap}
#wfdev #wfpers{margin-top:10px}
#wfdev #wfpers[hidden]{display:none}
#wfdev .wfseg.wrap button{flex:1 1 20%;min-width:56px}
#wfdev .wfseg button.on{background:#d9692a!important;border-color:#d9692a!important;color:#fff!important}
#wfdev .wfcmp{margin-top:10px;padding-top:8px;border-top:1px solid var(--ln);font-size:13px}
#wfdev .wfcmpt{font-weight:800;margin-bottom:4px}
#wfdev .wficons{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
#wfdev .wfic{box-shadow:none!important;display:flex;flex-direction:column;align-items:center;gap:4px;padding:6px 2px;border-radius:14px;border:2px solid transparent;background:var(--sf);color:var(--fg);font-size:12px;font-weight:700}
#wfdev .wfic.on{border-color:#d9692a!important;background:rgba(217,105,42,.22)!important}
#wfdev .wfic span{display:block;width:54px;height:54px;border-radius:50%;overflow:hidden}
#wfdev .wfic svg{width:100%;height:100%;display:block}
#wfdev .wfic em{font-style:normal}
#wfdev textarea.wffb{width:100%;min-height:110px;box-sizing:border-box;background:var(--sf);color:var(--fg);border:1px solid var(--ln);border-radius:12px;padding:10px;font:inherit;resize:none}
#wfdev .wfchk{display:flex;gap:8px;align-items:center;margin:8px 0;color:var(--fg)}
#wfdev .wfbtns{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
#wfdev .wfbtns button{flex:1 1 auto}
.wfpb{margin:0 2px}
</style>
"""

JS_TPL = r"""<script id="wf-ui-js">
(function(){
var DICT=__DICT__, PAD=__PAD__;
var IDX={en:{},es:{}};DICT.forEach(function(d){IDX.en[d[0]]=d[1];IDX.es[d[0]]=d[2]});
var PADR=PAD.map(function(p){return [new RegExp(p[0]),p[1],p[2]]});
var NAT=[['pt','Português'],['en','English'],['es','Español']];
var W=(typeof WF!=='undefined')?WF:null;
function wfget(k){try{return W&&W.pref?W.pref(k):localStorage.getItem('wf_'+k)||''}catch(e){return ''}}
function wfset(k,v){try{if(W&&W.setPref)W.setPref(k,v);else localStorage.setItem('wf_'+k,v)}catch(e){}}
var LANG='pt';
try{LANG=(W&&W.lang&&W.lang())||localStorage.getItem('wf_lang')||''}catch(e){}
if(LANG!=='pt'&&LANG!=='en'&&LANG!=='es'){var n=(navigator.language||'pt').slice(0,2);LANG=n==='es'?'es':n==='en'?'en':'pt'}
function T(pt){if(LANG==='pt')return pt;var m=IDX[LANG];return m[pt]||pt}
function tseg(s,lang){
  var m=IDX[lang];if(m[s]!==undefined)return m[s];
  for(var i=0;i<PADR.length;i++){var r=PADR[i][0].exec(s);if(r){var t=PADR[i][lang==='en'?1:2];return t.replace(/\$(\d)/g,function(_,k){return r[k]===undefined?'':r[k]})}}
  return null}
function trans(raw,lang){
  if(lang==='pt'||!raw)return raw;
  var lead=raw.match(/^\s*/)[0],trail=raw.match(/\s*$/)[0],core=raw.trim();
  if(!core||core.length>400)return raw;
  var out=tseg(core,lang);
  if(out===null&&core.indexOf(' · ')>0){
    var ps=core.split(' · '),ch=false;
    ps=ps.map(function(p){var o=tseg(p.trim(),lang);if(o===null)return p;ch=true;return o});
    if(ch)out=ps.join(' · ')}
  return out===null?raw:lead+out+trail}
var BUSY=false;
function doText(n){
  var v=n.nodeValue,base;
  if(n.__wft!==undefined&&v===n.__wft)base=n.__wfo;
  else{base=v;n.__wfo=v}
  var o=trans(base,LANG);
  n.__wft=(o!==base)?o:undefined;
  if(o!==v)n.nodeValue=o}
var ATTRS=['placeholder','aria-label','title'];
function doAttr(e){
  ATTRS.forEach(function(a){
    if(!e.hasAttribute||!e.hasAttribute(a))return;
    var k='wfo_'+a,t=k+'_t',cur=e.getAttribute(a),base;
    if(e[t]!==undefined&&cur===e[t])base=e[k];
    else{base=cur;e[k]=cur}
    var o=trans(base,LANG);
    e[t]=(o!==base)?o:undefined;
    if(o!==cur)e.setAttribute(a,o)})}
function walk(root,fn,afn){
  if(root.nodeType===3){fn(root);return}
  if(root.nodeType!==1&&root.nodeType!==9&&root.nodeType!==11)return;
  if(root.nodeType===1){var tg=root.tagName;if(tg==='SCRIPT'||tg==='STYLE')return;afn(root)}
  var c=root.firstChild;while(c){walk(c,fn,afn);c=c.nextSibling}}
function applyAll(){
  BUSY=true;
  try{walk(document.body,doText,doAttr)}catch(e){}
  BUSY=false;
  document.documentElement.lang=LANG==='pt'?'pt-BR':LANG}
var MO=new MutationObserver(function(ms){
  if(BUSY){return}
  BUSY=true;
  try{ms.forEach(function(m){
    if(m.type==='characterData'){doText(m.target)}
    else if(m.type==='attributes'){doAttr(m.target)}
    else m.addedNodes.forEach(function(n){walk(n,doText,doAttr)})})}catch(e){}
  BUSY=false});
MO.observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:ATTRS});

function setLang(l,ini){
  if(l===LANG&&!ini)return;
  LANG=l;try{localStorage.setItem('wf_lang',l);if(W&&W.setLang)W.setLang(l)}catch(e){}
  /* recarrega a página: partes montadas uma vez (Ajustes, Ajuda, painel) não trocavam de idioma e ficava tudo misturado */
  if(!ini){try{sessionStorage.setItem('wf_reabre','1');location.reload();return}catch(e){}}
  applyAll();
  document.querySelectorAll('[data-wflang]').forEach(function(b){b.classList.toggle('on',b.dataset.wflang===l)});
  try{if(typeof tick==='function')tick()}catch(e){}
  if(window.wfPausaRender)window.wfPausaRender()}

try{if(sessionStorage.getItem('wf_reabre')){sessionStorage.removeItem('wf_reabre');window.addEventListener('load',function(){setTimeout(function(){var b=document.getElementById('bset');if(b)b.click()},350)})}}catch(e){}
/* ---------- Ajustes: idioma e atualizações ---------- */
function mk(h){var d=document.createElement('div');d.innerHTML=h;return d.firstChild}
var pn=document.querySelector('#sheet .spn'),ref=document.getElementById('srvnote');
var DEVON=true;
function info(){fetch('/api/ytdlp').then(function(r){return r.json()}).then(function(j){
  var a=W&&W.versaoApp?W.versaoApp():'';
  var el=document.getElementById('wfv2');if(el)el.textContent='WaveFly YT '+(a?('v'+a):'')+' · yt-dlp '+(j.versao||'?')}).catch(function(){})}
if(pn){
  var g1=mk('<div class="g" id="wf-g-lang"><span class="l">Idioma / Language</span><div class="sg full">'+
    NAT.map(function(n){return '<button data-wflang="'+n[0]+'">'+n[1]+'</button>'}).join('')+'</div></div>');
  pn.insertBefore(g1,ref);
  g1.querySelectorAll('button').forEach(function(b){b.onclick=function(){setLang(b.dataset.wflang)};b.classList.toggle('on',b.dataset.wflang===LANG)});
  var g3=mk('<div class="g" id="wf-g-up"><span class="l">Atualizações</span><button class="rb" id="wfup"><span>Procurar atualizações</span></button><p class="wfver" id="wfv2"></p><div id="wfdevg"><span class="l" style="margin-top:12px;display:block">Desenvolvedor</span><button class="rb" id="wfdevopen"><span>Painel do desenvolvedor</span></button></div></div>');
  pn.insertBefore(g3,ref);
  if(W&&W.loginYoutube){
    var LTX={pt:['Login no YouTube (opcional)','O YouTube pode bloquear temporariamente os downloads quando os considera automáticos. Entrar com uma conta pode ajudar nos bloqueios mais difíceis, mas não os elimina. O app só usa o login depois que uma música é bloqueada.','O login não é obrigatório. Sem ele, o aplicativo continua funcionando, com maior chance de bloqueios.','Use uma conta secundária: o YouTube pode limitar contas usadas para muitos downloads.','Os dados de login ficam apenas neste aparelho.','Entrar na conta','Sair da conta','Conectado','Não conectado'],
      en:['YouTube sign-in (optional)','YouTube may temporarily block downloads when it sees them as automated. Signing in may help with the harder blocks, but does not remove them. The app only uses the sign-in after a song is blocked.','Signing in is not required. Without it the app keeps working, with a higher chance of blocks.','Use a secondary account: YouTube may limit accounts used for many downloads.','Sign-in data stays only on this device.','Sign in','Sign out','Connected','Not connected'],
      es:['Inicio de sesión en YouTube (opcional)','YouTube puede bloquear temporalmente las descargas cuando las considera automáticas. Iniciar sesión puede ayudar con los bloqueos más difíciles, pero no los elimina. La app solo usa el inicio de sesión después de que una canción sea bloqueada.','Iniciar sesión no es obligatorio. Sin ello, la app sigue funcionando, con más probabilidad de bloqueos.','Usa una cuenta secundaria: YouTube puede limitar cuentas usadas para muchas descargas.','Los datos de inicio de sesión quedan solo en este dispositivo.','Iniciar sesión','Cerrar sesión','Conectado','No conectado']};
    var LT=LTX[LANG]||LTX.pt;
    var g4=mk('<div class="g" id="wf-g-login"><span class="l">'+LT[0]+'</span><p class="wfver">'+LT[1]+'</p><p class="wfver">'+LT[2]+'</p><p class="wfver">'+LT[3]+'</p><p class="wfver">'+LT[4]+'</p><p class="wfver"><b id="wflst"></b></p><button class="rb" id="wflbt"><span></span></button></div>');
    pn.insertBefore(g4,g3);
    var LOGADO=false;
    function lstat(){fetch('/api/login').then(function(r){return r.json()}).then(function(j){LOGADO=!!j.logado;
      g4.querySelector('#wflst').textContent=LOGADO?LT[7]:LT[8];g4.querySelector('#wflbt span').textContent=LOGADO?LT[6]:LT[5]}).catch(function(){})}
    function fechaLgo(){document.getElementById('lgo').classList.remove('on')}
    function abreLgo(){document.getElementById('lgo').classList.add('on')}
    document.getElementById('lgoC').onclick=fechaLgo;
    document.getElementById('lgo').addEventListener('click',function(ev){if(ev.target===this)fechaLgo()});
    document.getElementById('lgoS').onclick=function(){fechaLgo();W.logoutYoutube();setTimeout(lstat,400)};
    g4.querySelector('#wflbt').onclick=function(){if(LOGADO){abreLgo()}else{W.loginYoutube()}};
    document.addEventListener('visibilitychange',function(){if(!document.hidden)setTimeout(lstat,500)});
    window.addEventListener('focus',function(){setTimeout(lstat,500)});lstat();
  }

  if(W&&W.btConfig){
    var g5=mk('<div class="g" id="wf-g-bt"><button class="rb" id="wfbt"><span>Bluetooth</span></button></div>');
    pn.insertBefore(g5,g3);
    g5.querySelector('#wfbt').onclick=function(){W.btConfig()};
  }
  g3.querySelector('#wfup').onclick=function(){
    if(W&&W.verificarAtualizacao)W.verificarAtualizacao();
    fetch('/api/ytdlp?forcar=1').then(function(r){return r.json()}).then(function(j){
      var m=j.resultado||'';
      if(m.indexOf('baixada')===0)toast(LANG==='en'?'yt-dlp updated. Restart the app to use it.':LANG==='es'?'yt-dlp actualizado. Reinicia la app para usarlo.':'yt-dlp atualizado. Reabra o app para usar.');
      else if(m.indexOf('erro')===0)toast(LANG==='en'?'Could not check yt-dlp now.':LANG==='es'?'No se pudo comprobar yt-dlp ahora.':'Não consegui verificar o yt-dlp agora.');
      else toast(LANG==='en'?'yt-dlp is up to date.':LANG==='es'?'yt-dlp está al día.':'yt-dlp está em dia.');
      info()}).catch(function(){})};
  info();
  g3.querySelector('#wfdevopen').onclick=function(){devAbrir()};
}

/* ---------- Ajuda (?) ---------- */
(function(){
  var AJ_PT=[
   ["O que é o WaveFly YT",["Um app para baixar músicas e vídeos do YouTube e guardar no seu celular. Depois você ouve tudo dentro do próprio app, mesmo sem internet.","Tudo fica no seu aparelho. O app não pede conta nem senha."]],
   ["Como baixar",["<ul><li>Cole links do YouTube ou YouTube Music (vídeos, músicas e playlists) na tela <b>Baixar</b> e toque em <b>Baixar</b>. Outros sites e transmissões ao vivo não funcionam. Também dá para pesquisar na aba <b>Buscar</b>.</li><li>Numa playlist, você escolhe quais músicas quer.</li><li>A fila continua com a tela apagada e retoma sozinha se o app for fechado.</li></ul>"]],
   ["Formatos",["<ul><li><b>MP3:</b> 192 kbps, funciona em qualquer aparelho.</li><li><b>M4A / Opus:</b> o áudio original, sem conversão.</li><li><b>Vídeo MP4:</b> 360p, 720p ou 1080p.</li></ul>"]],
   ["A fila de downloads",["<ul><li><b>Pausar tudo</b>, <b>Cancelar tudo</b> e <b>Tentar de novo</b> nas falhas.</li><li><b>Forçar</b> baixa mesmo uma música que já existe.</li><li>Se o YouTube bloquear por muitos pedidos, o app faz uma pausa curta e continua sozinho.</li></ul>"]],
   ["Biblioteca",["<ul><li>Três telas: <b>Músicas</b>, <b>Playlists</b> e <b>Vídeos</b>. Toque em <b>Ouvir</b> para tocar.</li><li>Marque itens para <b>Mover / Copiar</b>, <b>Editar</b>, <b>Apagar</b> ou <b>Converter p/ MP3</b> (vídeos). Marque uma playlist para <b>Renomear</b>.</li><li><b>Nova playlist</b> cria uma vazia. <b>Repetidas</b> acha músicas duplicadas.</li></ul>"]],
   ["Player",["<ul><li>Ao reabrir o app, a última música aparece pausada no ponto onde parou.</li><li>Com a tela apagada, a música continua e aparece uma notificação com os controles.</li><li>Nos vídeos, o botão de tela cheia expande a imagem; para sair, use o voltar do celular.</li></ul>"]],
   ["Login no YouTube (opcional)",["Em Ajustes, você pode entrar com uma conta do YouTube para ajudar quando o YouTube bloqueia os downloads. Use uma conta secundária. Os dados ficam só no seu aparelho."]],
   ["Bluetooth",["Em <b>Ajustes → Bluetooth</b> o app abre o Bluetooth do Android, onde você pareia o carro, o rádio ou o fone. Ao desconectar ou tirar o fone, a música pausa."]],
   ["Ajustes",["<ul><li><b>Vídeo fora do ar:</b> o app pode oferecer ou procurar sozinho outra versão parecida (<b>Alternativa</b>).</li><li><b>Painel do desenvolvedor:</b> condições de download (só Wi-Fi, só carregando, bateria mínima), download mais rápido e o registro do que aconteceu, que fica salvo até você tocar em <b>Limpar</b>.</li><li><b>Procurar atualizações:</b> se algo parar de funcionar, comece por aqui.</li></ul>"]],
   ["Bom saber",["<ul><li>Precisa de internet só para baixar.</li><li>Vídeo privado, apagado ou bloqueado no seu país não pode ser baixado; tente <b>Alternativa</b>.</li><li>Quando a fila termina, o app avisa com uma notificação.</li><li>Baixe só o que você tem direito de ter.</li></ul>"]]
  ];
var AJ_EN=[
   ["What is WaveFly YT",["An app to download music and videos from YouTube and keep them on your phone. Then you listen to everything inside the app itself, even without internet.","Everything stays on your device. The app does not ask for an account or password."]],
   ["How to download",["<ul><li>Paste YouTube or YouTube Music links (videos, songs and playlists) on the <b>Download</b> screen and tap <b>Download</b>. Other sites and live streams do not work. You can also search in the <b>Search</b> tab.</li><li>In a playlist, you choose which songs you want.</li><li>The queue keeps going with the screen off and resumes by itself if the app is closed.</li></ul>"]],
   ["Formats",["<ul><li><b>MP3:</b> 192 kbps, works on any device.</li><li><b>M4A / Opus:</b> the original audio, no conversion.</li><li><b>Video MP4:</b> 360p, 720p or 1080p.</li></ul>"]],
   ["The download queue",["<ul><li><b>Pause all</b>, <b>Cancel all</b> and <b>Try again</b> on failures.</li><li><b>Force</b> downloads even a song that already exists.</li><li>If YouTube blocks too many requests, the app takes a short break and continues by itself.</li></ul>"]],
   ["Library",["<ul><li>Three screens: <b>Songs</b>, <b>Playlists</b> and <b>Videos</b>. Tap <b>Listen</b> to play.</li><li>Select items to <b>Move / Copy</b>, <b>Edit</b>, <b>Delete</b> or <b>Convert to MP3</b> (videos). Select a playlist to <b>Rename</b> it.</li><li><b>New playlist</b> creates an empty one. <b>Duplicates</b> finds repeated songs.</li></ul>"]],
   ["Player",["<ul><li>When you reopen the app, the last song shows up paused where it stopped.</li><li>With the screen off, the music keeps playing and a notification with controls appears.</li><li>On videos, the full-screen button expands the picture; use the phone's back button to leave.</li></ul>"]],
   ["YouTube sign-in (optional)",["In Settings, you can sign in with a YouTube account to help when YouTube blocks downloads. Use a secondary account. Your data stays only on your device."]],
   ["Bluetooth",["In <b>Settings → Bluetooth</b> the app opens Android Bluetooth, where you pair your car, stereo or headphones. When it disconnects or the headphones are unplugged, the music pauses."]],
   ["Settings",["<ul><li><b>Video unavailable:</b> the app can offer or automatically look for another similar version (<b>Alternative</b>).</li><li><b>Developer panel:</b> download conditions (Wi-Fi only, charging only, minimum battery), faster download and the log of what happened, which stays saved until you tap <b>Clear</b>.</li><li><b>Check for updates:</b> if something stops working, start here.</li></ul>"]],
   ["Good to know",["<ul><li>You only need internet to download.</li><li>A private, deleted or country-blocked video cannot be downloaded; try <b>Alternative</b>.</li><li>When the queue finishes, the app tells you with a notification.</li><li>Download only what you have the right to have.</li></ul>"]]
  ];
var AJ_ES=[
   ["Qué es WaveFly YT",["Una app para descargar música y videos de YouTube y guardarlos en tu teléfono. Luego escuchas todo dentro de la propia app, incluso sin internet.","Todo queda en tu dispositivo. La app no pide cuenta ni contraseña."]],
   ["Cómo descargar",["<ul><li>Pega enlaces de YouTube o YouTube Music (videos, canciones y listas) en la pantalla <b>Descargar</b> y toca <b>Descargar</b>. Otros sitios y transmisiones en vivo no funcionan. También puedes buscar en la pestaña <b>Buscar</b>.</li><li>En una lista, eliges qué canciones quieres.</li><li>La cola sigue con la pantalla apagada y se reanuda sola si se cierra la app.</li></ul>"]],
   ["Formatos",["<ul><li><b>MP3:</b> 192 kbps, funciona en cualquier dispositivo.</li><li><b>M4A / Opus:</b> el audio original, sin conversión.</li><li><b>Video MP4:</b> 360p, 720p o 1080p.</li></ul>"]],
   ["La cola de descargas",["<ul><li><b>Pausar todo</b>, <b>Cancelar todo</b> y <b>Reintentar</b> en los fallos.</li><li><b>Forzar</b> descarga incluso una canción que ya existe.</li><li>Si YouTube bloquea por muchas peticiones, la app hace una pausa corta y continúa sola.</li></ul>"]],
   ["Biblioteca",["<ul><li>Tres pantallas: <b>Canciones</b>, <b>Listas</b> y <b>Videos</b>. Toca <b>Escuchar</b> para reproducir.</li><li>Marca elementos para <b>Mover / Copiar</b>, <b>Editar</b>, <b>Borrar</b> o <b>Convertir a MP3</b> (videos). Marca una lista para <b>Renombrar</b>.</li><li><b>Nueva lista</b> crea una vacía. <b>Repetidas</b> encuentra canciones duplicadas.</li></ul>"]],
   ["Reproductor",["<ul><li>Al reabrir la app, la última canción aparece en pausa donde se quedó.</li><li>Con la pantalla apagada, la música sigue y aparece una notificación con controles.</li><li>En los videos, el botón de pantalla completa expande la imagen; para salir, usa el botón atrás del teléfono.</li></ul>"]],
   ["Inicio de sesión en YouTube (opcional)",["En Ajustes, puedes iniciar sesión con una cuenta de YouTube para ayudar cuando YouTube bloquea las descargas. Usa una cuenta secundaria. Los datos quedan solo en tu dispositivo."]],
   ["Bluetooth",["En <b>Ajustes → Bluetooth</b> la app abre el Bluetooth de Android, donde emparejas el auto, el equipo o los auriculares. Al desconectarlo o quitar los auriculares, la música se pausa."]],
   ["Ajustes",["<ul><li><b>Video no disponible:</b> la app puede ofrecer o buscar sola otra versión parecida (<b>Alternativa</b>).</li><li><b>Panel de desarrollador:</b> condiciones de descarga (solo Wi-Fi, solo cargando, batería mínima), descarga más rápida y el registro de lo que pasó, que queda guardado hasta que toques <b>Limpiar</b>.</li><li><b>Buscar actualizaciones:</b> si algo deja de funcionar, empieza por aquí.</li></ul>"]],
   ["Bueno saber",["<ul><li>Solo necesitas internet para descargar.</li><li>Un video privado, borrado o bloqueado en tu país no se puede descargar; prueba <b>Alternativa</b>.</li><li>Cuando termina la cola, la app avisa con una notificación.</li><li>Descarga solo lo que tienes derecho a tener.</li></ul>"]]
  ];
function ajl(){return LANG==='en'?AJ_EN:LANG==='es'?AJ_ES:AJ_PT}
  function abre(){
    if(document.getElementById('wfhelp'))return;
    var h='<div id="wfhelp"><div class="wfbar"><h2>Ajuda</h2><button class="t" id="wfhx">Fechar</button></div><p class="wfhi">Tudo o que o WaveFly faz, em poucas palavras.</p>';
    ajl().forEach(function(a,i){h+='<details'+(i===0?' open':'')+'><summary>'+a[0]+'</summary><div class="wfhb">'+a[1].map(function(x){return /^</.test(x)?x:'<p>'+x+'</p>'}).join('')+'</div></details>'});
    var d=mk(h+'</div>');document.body.appendChild(d);
    d.querySelector('#wfhx').onclick=function(){d.remove()};
  }
  function liga(){
    var shx=document.getElementById('shx');if(!shx||document.getElementById('wfhq'))return;
    var w=document.createElement('span');w.style.cssText='display:flex;align-items:center;gap:10px';
    shx.parentNode.insertBefore(w,shx);
    var b=mk('<button class="wfhq" id="wfhq" aria-label="Ajuda" title="Ajuda">?</button>');
    w.appendChild(b);w.appendChild(shx);b.onclick=abre;
  }
  liga();
})();

/* ---------- Pausar tudo (fila de downloads) ---------- */
var PAUSADO=false;
(function(){
  var bc=document.getElementById('bcanc');if(!bc)return;
  var bp=mk('<button class="t wfpb" id="bpausa">Pausar tudo</button>');bc.parentNode.insertBefore(bp,bc);
  var bf=mk('<button class="t wfpb" id="btfal" hidden>Tentar de novo as falhas</button>');bc.parentNode.insertBefore(bf,bc);
  var ba=mk('<button class="t wfpb" id="btalt" hidden>Tentar versões alternativas</button>');bc.parentNode.insertBefore(ba,bc);
  var ATIVOS=0,FALHAS=0,ALTS=0;
  function pinta(){bp.textContent=PAUSADO?T('Continuar'):T('Pausar tudo');bp.hidden=!(PAUSADO||ATIVOS>0);bf.hidden=!FALHAS;bf.textContent=T('Tentar de novo as falhas')+' ('+FALHAS+')';ba.hidden=!ALTS;ba.disabled=false;ba.textContent=T('Tentar versões alternativas')+' ('+ALTS+')'}
  function aplica(j){PAUSADO=!!j.pausado;ATIVOS=j.ativos||0;FALHAS=j.falhas||0;ALTS=j.alts||0;pinta()}
  ba.onclick=function(){ba.disabled=true;ba.textContent=T('Procurando alternativa…');fetch('/api/pausa?alts=1').then(function(r){return r.json()}).then(function(j){aplica(j);try{tick()}catch(e){}}).catch(function(){})};
  bp.onclick=function(){fetch('/api/pausa?v='+(PAUSADO?0:1)).then(function(r){return r.json()}).then(function(j){aplica(j);try{tick()}catch(e){}}).catch(function(){})};
  bf.onclick=function(){fetch('/api/pausa?falhas=1').then(function(r){return r.json()}).then(function(j){aplica(j);try{tick()}catch(e){}}).catch(function(){})};
  function ler(){if(document.hidden)return;fetch('/api/pausa').then(function(r){return r.json()}).then(aplica).catch(function(){})}
  setInterval(ler,2000);ler();
  window.wfPausaRender=pinta;
})();

/* ---------- Painel do desenvolvedor ---------- */
var DEVT=null;
function aplicaRapido(){try{var q='/api/dev?rede='+Math.min(4,wfget('dev_rede4')||4)+'&conv='+Math.min(4,wfget('dev_conv4')||4)+'&longas='+(wfget('dev_longas2')===''||wfget('dev_longas2')==null?0:wfget('dev_longas2'))+'&wifi='+(wfget('dev_wifi')==='1'?1:0)+'&carga='+(wfget('dev_carga')==='1'?1:0)+'&batmin='+(wfget('dev_batmin')===''||wfget('dev_batmin')==null?20:wfget('dev_batmin'))+'&cliente='+(wfget('dev_cli')||'padrao');fetch(q).then(function(){if(wfget('dev_rapido')==='1')fetch('/api/dev?rapido=1')})}catch(e){}}
aplicaRapido();
function devAbrir(){
  if(document.getElementById('wfdev'))return;
  var d=mk('<div id="wfdev"><div class="wfbar"><h2>Desenvolvedor</h2><button class="t" id="wfdx">Fechar</button></div>'+
    '<div class="wfcx"><div class="wfrow"><span class="wft">Download mais rápido</span><label class="wfsw"><input type="checkbox" id="wfrap"><i></i></label></div>'+
    '<p class="note" id="wfmodo"></p><p class="note">Vale para downloads em MP3: baixa e converte várias músicas ao mesmo tempo (você escolhe quantas), com esperas curtas, e grava título e capa direto no arquivo. Se o YouTube bloquear, volta sozinho ao ritmo normal.</p></div>'+
    '<div class="wfcx"><h3>Predefinições</h3><div class="wfseg" id="wfpre"></div><div class="note" id="wfpred"></div>'+
    '<div id="wfpers" hidden><div class="wfrow"><span class="wft">Downloads ao mesmo tempo</span></div><span class="wfseg" id="wfsr"></span>'+
    '<div class="wfrow" style="margin-top:8px"><span class="wft">Conversões ao mesmo tempo</span></div><span class="wfseg" id="wfsc"></span>'+
    '<p class="note">Mais simultâneas = mais rápido, mas esquenta mais o celular e aumenta o risco de bloqueio do YouTube. Se bloquear, o freio automático volta ao ritmo normal. Downloads: o limite é o YouTube (bloqueio). Conversões: o limite é o processador do celular.</p></div></div>'+
    '<div class="wfcx"><h3>Player e notificação</h3><div class="wfrow"><span class="wft">Pulo dos botões (segundos)</span></div><span class="wfseg" id="wfps"></span>'+
    '<p class="note">⏮ volta ao início da música se ela já passou de 3 segundos; um segundo toque vai para a anterior. Músicas com 10 minutos ou mais continuam de onde pararam.</p></div>'+
    '<div class="wfcx"><h3>Condições para baixar</h3>'+
    '<div class="wfrow"><span class="wft">Só no Wi-Fi</span><label class="wfsw"><input type="checkbox" id="wfcw"><i></i></label></div>'+
    '<div class="wfrow"><span class="wft">Só carregando</span><label class="wfsw"><input type="checkbox" id="wfcc"><i></i></label></div>'+
    '<div class="wfrow"><span class="wft">Bateria mínima</span><span class="wfstep"><button type="button" id="wfbm">−</button><b id="wfbv"></b><button type="button" id="wfbp">+</button></span></div>'+
    '<p class="note">Se uma condição não for atendida, o app não inicia novas músicas e avisa o motivo; o que já está baixando termina. Volta sozinho quando a condição for atendida. Com o carregador conectado, a bateria mínima não vale. Bateria mínima 0% = desligada.</p><p class="note" id="wfcb"></p></div>'+
    '<div class="wfcx"><h3>Músicas longas</h3><div class="wfrow"><span class="wft">Baixar até (minutos)</span></div><span class="wfseg wrap" id="wfsl"></span><p class="note">Músicas em MP3 acima do limite (com 3 minutos de margem) são puladas e aparecem como “Longa demais”. “Sempre” baixa qualquer duração. As curtas são baixadas primeiro.</p></div>'+
    '<div class="wfcx"><h3>Cliente do YouTube</h3><span class="wfseg wrap" id="wfcl"></span><p class="note">Para testar qual bloqueia menos: baixe umas 15 músicas com cada opção e compare os relatórios. “Padrão” deixa o yt-dlp escolher. Se uma opção falhar muito, volte para Padrão.</p></div>'+
    '<div class="wfcx"><h3>Último lote</h3><table id="wflo"></table></div>'+
    '<div class="wfcx"><h3>Fila (detalhe)</h3><div class="wfq" id="wffi"></div></div>'+
    '<div class="wfcx"><h3>Tempo médio por música</h3><table id="wftb"></table></div>'+
    '<div class="wfcx"><h3>Contagem</h3><table id="wfct"></table></div>'+
    '<div class="wfcx"><h3>Aparelho</h3><table id="wfap"></table></div>'+
    '<div class="wfcx"><h3>Registro</h3><div class="wflog" id="wflg"></div><div class="wfbtns"><button id="wfca">Copiar tudo</button><button id="wfcp">Copiar registro</button><button id="wflp">Limpar</button></div></div></div>');
  document.body.appendChild(d);
  var sw=d.querySelector('#wfrap');
  sw.checked=wfget('dev_rapido')==='1';
  sw.onchange=function(){wfset('dev_rapido',sw.checked?'1':'');fetch('/api/dev?rapido='+(sw.checked?1:0)).then(function(){devAtualiza()})};
  function seg(id,chave,pad){var el=d.querySelector(id),at=Math.min(4,+(wfget(chave)||pad));
    el.innerHTML=[2,3,4].map(function(n){return '<button type="button" data-n="'+n+'" class="'+(n===at?'on':'')+'">'+n+'</button>'}).join('');
    el.onclick=function(ev){var b=ev.target.closest('button');if(!b)return;wfset(chave,b.dataset.n);
      [].forEach.call(el.children,function(c){c.classList.toggle('on',c===b)});fetch('/api/dev?'+(chave==='dev_rede4'?'rede':'conv')+'='+b.dataset.n).then(devAtualiza)}}
  seg('#wfsr','dev_rede4',4);seg('#wfsc','dev_conv4',4);
  (function(){var el=d.querySelector('#wfsl'),op=[10,20,30,50,60,120,0],v=wfget('dev_longas2');v=(v===''||v==null)?0:+v;
    el.innerHTML=op.map(function(n){return '<button type="button" data-n="'+n+'" class="'+(n===v?'on':'')+'">'+(n?n:T('Sempre'))+'</button>'}).join('');
    el.onclick=function(ev){var b=ev.target.closest('button');if(!b)return;wfset('dev_longas2',b.dataset.n);[].forEach.call(el.children,function(c){c.classList.toggle('on',c===b)});fetch('/api/dev?longas='+b.dataset.n).then(devAtualiza)}})();
  (function(){var el=d.querySelector('#wfcl'),op=[['padrao','Padrão'],['tv','tv'],['web_embedded','web_embedded'],['android_vr','android_vr'],['mweb','mweb']],v=wfget('dev_cli')||'padrao';
    el.innerHTML=op.map(function(o){return '<button type="button" data-n="'+o[0]+'" class="'+(o[0]===v?'on':'')+'">'+T(o[1])+'</button>'}).join('');
    el.onclick=function(ev){var b=ev.target.closest('button');if(!b)return;wfset('dev_cli',b.dataset.n);[].forEach.call(el.children,function(c){c.classList.toggle('on',c===b)});fetch('/api/dev?cliente='+b.dataset.n).then(devAtualiza)}})();
  (function(){var PRE=[['eco',2,'Economia',{pt:'2 downloads e 2 conversões ao mesmo tempo. Use com bateria baixa, quando o celular estiver esquentando ou você estiver usando o celular para outra coisa. É mais lento (cerca de metade da velocidade) e gasta menos bateria.',en:'2 downloads and 2 conversions at the same time. Use on low battery, when the phone is getting hot or you are using it for something else. Slower (about half the speed) and uses less battery.',es:'2 descargas y 2 conversiones a la vez. Úsalo con batería baja, cuando el teléfono se caliente o lo uses para otra cosa. Más lento (cerca de la mitad de velocidad) y gasta menos batería.'}],
      ['equ',4,'Equilibrado',{pt:'4 downloads e 4 conversões ao mesmo tempo. Para o dia a dia: melhor equilíbrio entre velocidade, calor e bateria. Nos testes, 30 músicas (inclusive faixas longas) em cerca de 13 min. Recomendado.',en:'4 downloads and 4 conversions at the same time. For everyday use: best balance between speed, heat and battery. In tests, 30 songs (including long tracks) in about 13 min. Recommended.',es:'4 descargas y 4 conversiones a la vez. Para el día a día: mejor equilibrio entre velocidad, calor y batería. En pruebas, 30 canciones (con pistas largas) en unos 13 min. Recomendado.'}],
      ['per',0,'Personalizado',{pt:'Você escolhe quantos downloads e quantas conversões ao mesmo tempo (de 2 a 4). Se os números coincidirem com uma predefinição, ela fica marcada.',en:'You choose how many downloads and conversions run at the same time (2 to 4). If the numbers match a preset, that preset is highlighted.',es:'Tú eliges cuántas descargas y conversiones a la vez (de 2 a 4). Si los números coinciden con un preajuste, ese preajuste queda marcado.'}]];
    var el=d.querySelector('#wfpre'),de=d.querySelector('#wfpred'),pp=d.querySelector('#wfpers');
    function marca(){var r=Math.min(4,+(wfget('dev_rede4')||4)),c=Math.min(4,+(wfget('dev_conv4')||4)),pers=wfget('dev_pers')==='1',on=-1;
      PRE.forEach(function(p,i){if(p[1]&&p[1]===r&&p[1]===c)on=i});if(on<0)on=2;
      [].forEach.call(el.children,function(b){b.classList.toggle('on',+b.dataset.i===on)});
      pp.hidden=!(pers||on===2);
      var p=PRE[on];de.innerHTML='<div style="margin-top:6px"><b>'+T(p[2])+'</b> — '+(p[3][LANG]||p[3].pt)+'</div>'}
    el.innerHTML=PRE.map(function(p,i){return '<button type="button" data-i="'+i+'">'+T(p[2])+'</button>'}).join('');
    el.onclick=function(ev){var b=ev.target.closest('button');if(!b)return;var p=PRE[+b.dataset.i];
      if(!p[1]){wfset('dev_pers','1');marca();return}
      wfset('dev_pers','');wfset('dev_rede4',String(p[1]));wfset('dev_conv4',String(p[1]));
      [['#wfsr'],['#wfsc']].forEach(function(x){[].forEach.call(d.querySelector(x[0]).children,function(c){c.classList.toggle('on',+c.dataset.n===p[1])})});
      marca();fetch('/api/dev?rede='+p[1]+'&conv='+p[1]).then(devAtualiza)};
    marca();d.addEventListener('click',function(ev){if(ev.target.closest('#wfsr,#wfsc')){wfset('dev_pers','1');setTimeout(marca,0)}})})();
  (function(){var ps=d.querySelector('#wfps'),pv=wfget('passo')||'10';
    ps.innerHTML=['10','15','30'].map(function(n){return '<button type="button" data-v="'+n+'" class="'+(n===pv?'on':'')+'">'+n+'</button>'}).join('');
    function liga(el,chave){el.onclick=function(ev){var b=ev.target.closest('button');if(!b)return;wfset(chave,b.dataset.v);[].forEach.call(el.children,function(c){c.classList.toggle('on',c===b)});try{window.wfRep()}catch(e){}}}
    liga(ps,'passo')})();
  (function(){var cw=d.querySelector('#wfcw'),cc=d.querySelector('#wfcc'),bv=d.querySelector('#wfbv');
    var bm=wfget('dev_batmin');bm=(bm===''||bm==null)?20:+bm;cw.checked=wfget('dev_wifi')==='1';cc.checked=wfget('dev_carga')==='1';
    function pinta(){bv.textContent=bm?bm+'%':T('Desl.')}
    function envia(){fetch('/api/dev?wifi='+(cw.checked?1:0)+'&carga='+(cc.checked?1:0)+'&batmin='+bm).then(devAtualiza)}
    cw.onchange=function(){wfset('dev_wifi',cw.checked?'1':'');envia()};cc.onchange=function(){wfset('dev_carga',cc.checked?'1':'');envia()};
    d.querySelector('#wfbm').onclick=function(){bm=Math.max(0,bm-5);wfset('dev_batmin',String(bm));pinta();envia()};
    d.querySelector('#wfbp').onclick=function(){bm=Math.min(50,bm+5);wfset('dev_batmin',String(bm));pinta();envia()};pinta()})();
  d.querySelector('#wfdx').onclick=function(){clearInterval(DEVT);DEVT=null;d.remove()};
  d.querySelector('#wflp').onclick=function(){conf(T('Limpar o registro? Isso não pode ser desfeito.'),T('Limpar')).then(function(ok){if(ok)fetch('/api/dev?limpar=1').then(function(){devAtualiza()})})};
  function copia(t,msg){try{if(W&&W.copiar){W.copiar(t);toast(T(msg));return}}catch(e){}
    try{var ta=document.createElement('textarea');ta.value=t;document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();toast(T(msg))}catch(e){}}
  function relatorio(comLog){return fetch('/api/dev').then(function(r){return r.json()}).then(function(j){
    var v='',ap='';try{if(W&&W.versaoApp)v=W.versaoApp()}catch(e){}
    try{if(W&&W.info){var i=JSON.parse(W.info());ap='Bateria '+i.bat+'%'+(i.carregando?' (carregando)':'')+' · Memória do app '+i.memMb+' MB · Rede '+i.rede}}catch(e){}
    if(j.erro)return 'WaveFly YT '+v+'\n'+ap+'\nERRO ao montar o relatório: '+j.erro;
    var m=j.medias||{},md=j.medianas||{};
    var L=['WaveFly YT '+v,'Aparelho: '+(navigator.userAgent||''),ap,'Idioma: '+LANG,'',
      'Modo: '+(j.freio?'freio ativo':j.rapido?'rápido':'normal')+' · downloads '+j.rede_n+' · conversões '+j.conv_n,
      'Concluídas '+j.ok+' · Falhas '+j.falha+' · Na fila '+((j.cont||{}).fila||0)+' · Baixando '+((j.cont||{}).baixando||0),
      'Médias ('+j.n+' músicas): info '+m.info+'s · download '+m.dl+'s · conversão '+m.conv+'s · espera '+m.espera+'s · total '+m.total+'s · '+j.por_hora+'/h',
      'Medianas: total '+md.total+'s · conversão '+md.conv+'s'];
    [['Normal',j.normal],['Rápido',j.veloz]].forEach(function(x){var r=x[1];if(r&&r.n)L.push('Lote '+x[0]+': '+r.n+' músicas · '+r.medias.total+'s · '+r.por_hora+'/h')});
    var fd=j.falhas_det||[];if(fd.length){
      var ST={final:'FALHA FINAL',rec:'recuperada (baixou depois)',troc:'trocada por alternativa'};
      var fin=fd.filter(function(f){return f.fim==='final'}),rec=fd.filter(function(f){return f.fim==='rec'}).length,tro=fd.filter(function(f){return f.fim==='troc'}).length;
      var pend=fd.length-fin.length-rec-tro;
      L.push('','Tentativas que falharam (últimas '+fd.length+'): '+fin.length+' falha(s) final(is) · '+rec+' recuperada(s) · '+tro+' trocada(s)'+(pend>0?' · '+pend+' em andamento':''));
      var ordem=fd.slice().sort(function(a,b){return (b.fim==='final')-(a.fim==='final')});
      ordem.forEach(function(f){L.push((ST[f.fim]||'em andamento')+' · '+f.t+' · '+f.titulo+' · '+Math.round((f.dur||0)/60)+' min · '+f.tent+' tentativa(s) · '+f.url+'\n   '+f.erro+(f.fim==='rec'?'':(f.tb?'\n   ['+f.tb+']':'')))})}
    var fn=j.finais||[];if(fn.length){L.push('','Todas as falhas finais ('+fn.length+'):');fn.forEach(function(x){L.push(x.t+' · '+x.titulo+' · '+x.motivo+' · '+x.url)})}
    var tr=j.trocadas||[];if(tr.length){L.push('','Trocadas por alternativa ('+tr.length+'):');tr.forEach(function(x){L.push(x.t+' · '+x.titulo+' · '+x.de+' → '+x.para)})}
    L.push('Músicas longas: '+(j.longas_min?'até '+j.longas_min+' min':'sempre baixar'));
    L.push('Cliente do YouTube: '+(j.cliente||'padrão'));
    var cd=j.cond||{};L.push('Condições: Wi-Fi '+(cd.wifi?'sim':'não')+' · carregando '+(cd.carga?'sim':'não')+' · bateria mínima '+(cd.bat_min?cd.bat_min+'%':'desligada')+(j.bloqueio?' · AGORA: '+j.bloqueio:''));
    if(j.aparelho)L.push('Temperatura '+j.aparelho.temp+' °C · estado térmico '+j.aparelho.termico);
    L.push('Leitura do aparelho: '+(j.leitura_ok?'ok':'FALHOU')+(j.leitura_ha!=null?' (há '+j.leitura_ha+'s)':'')+(j.aparelho?' · bateria '+j.aparelho.bat+'% · '+(j.aparelho.carregando?'carregando':'na bateria')+' · rede '+j.aparelho.rede:'')+' · bloqueio agora: '+(j.bloqueio||'nenhum')+' · esfriando: '+(j.esfriar_s?j.esfriar_s+'s':'não')+' · pausado: '+(j.pausado?'sim':'não'));
    (j.lotes||[]).forEach(function(l){L.push('Lote '+l.t+': '+l.musicas+' músicas · '+Math.floor(l.seg/60)+'min'+(l.seg%60)+'s · bateria '+l.bat_ini+'→'+l.bat_fim+'%'+(l.carga?' (carregando)':'')+' · temp '+l.temp_ini+'→'+l.temp_max+' °C · térmico '+l.termico+' · '+(l.rap?'rápido':'normal')+' '+l.rede_n+'/'+l.conv_n)});
    var fi=j.fila_int||[];if(fi.length){L.push('','Fila agora:');fi.forEach(function(x){L.push('#'+x.id+' '+x.st+' tent '+x.tent+' mét '+x.alt+' '+Math.round((x.dur||0)/60)+'min info '+x.info+' dl '+x.dl+' conv '+x.conv)})}
    if(comLog!==false){L.push('','Registro:');L=L.concat((j.log||[]).slice(-40).map(function(x){return x.t+' ['+x.tipo+'] '+x.msg}))}
    return L.join('\n')})}
  d.querySelector('#wfca').onclick=function(){relatorio(true).then(function(t){copia(t,'Relatório copiado')})};
  d.querySelector('#wfcp').onclick=function(){var t=d.querySelector('#wflg').dataset.txt||'';
    try{if(W&&W.copiar){W.copiar(t);toast(T('Registro copiado'));return}}catch(e){}
    try{var ta=document.createElement('textarea');ta.value=t;document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();toast(T('Registro copiado'))}catch(e){}};
  devAtualiza();DEVT=setInterval(devAtualiza,2000);
}
function lin(a,b){return '<tr><td>'+a+'</td><td>'+b+'</td></tr>'}
function cmp(j){
  function l(nome,r){return r&&r.n?'<div class="wfcmpl"><b>'+nome+'</b> · '+r.n+' '+T('músicas')+' · '+r.medias.total+' s · '+r.por_hora+'/h</div>':''}
  var t=l(T('Normal'),j.normal)+l(T('Rápido'),j.veloz);
  return t?'<div class="wfcmp"><div class="wfcmpt">'+T('Comparação do lote')+'</div>'+t+'</div>':''}
function devAtualiza(){
  var d=document.getElementById('wfdev');if(!d)return;
  fetch('/api/dev').then(function(r){return r.json()}).then(function(j){
    if(j.erro||typeof j.rapido!=='boolean'){var me=d.querySelector('#wfmodo');if(me)me.textContent='Erro: '+(j.erro||'sem resposta');return}
    var sw=d.querySelector('#wfrap');sw.checked=!!j.rapido;
    var modo=j.freio?{pt:'Freio ativo: voltou ao ritmo normal por causa de um bloqueio.',en:'Brake on: back to normal speed because of a block.',es:'Freno activo: volvió al ritmo normal por un bloqueo.'}[LANG]:j.rapido?{pt:'Modo rápido em uso.',en:'Fast mode in use.',es:'Modo rápido en uso.'}[LANG]:{pt:'Modo normal.',en:'Normal mode.',es:'Modo normal.'}[LANG];
    var mm=d.querySelector('#wfmodo');mm.textContent=modo+(j.pausado?(' '+T('Downloads pausados.')):'');
    var m=j.medias||{};
    d.querySelector('#wftb').innerHTML=j.n?lin(T('Informações'),m.info+' s')+lin('Download',m.dl+' s')+lin(T('Conversão'),m.conv+' s')+lin(T('Espera'),m.espera+' s')+lin('Total',m.total+' s')+lin(T('Mediana (total)'),(j.medianas||{}).total+' s')+lin(T('Mediana (conversão)'),(j.medianas||{}).conv+' s')+lin(T('Músicas por hora'),j.por_hora)+lin(T('Amostra'),j.n)+cmp(j):'<tr><td>'+T('Sem medidas ainda. Baixe algumas músicas.')+'</td></tr>';
    var c=j.cont||{};
    d.querySelector('#wfct').innerHTML=lin(T('Concluídas'),j.ok)+lin(T('Falhas'),j.falha)+lin(T('Na fila'),c.fila||0)+lin('Baixando',c.baixando||0)+lin(T('Repetidas'),c.duplicada||0)+lin(T('Puladas'),c.pulada||0);
    var lg=(j.log||[]).map(function(x){return x.t+' ['+x.tipo+'] '+x.msg}).join('\n');
    var el=d.querySelector('#wflg');el.textContent=lg||T('Sem eventos.');el.dataset.txt=lg;
    var ap='';try{if(W&&W.info){var i=JSON.parse(W.info());ap=lin(T('Bateria'),i.bat+'%'+(i.carregando?' ⚡':''))+lin(T('Memória do app'),i.memMb+' MB')+lin(T('Rede'),i.rede)}}catch(e){}
    var A=j.aparelho;if(A)ap+=lin(T('Temperatura'),A.temp+' °C · '+T('térmico')+' '+A.termico);
    d.querySelector('#wfap').innerHTML=ap||lin('—','—');
    d.querySelector('#wfcb').textContent=j.bloqueio?('⏸️ '+T(j.bloqueio)):'';
    var L=(j.lotes||[]).slice(-1)[0];
    d.querySelector('#wflo').innerHTML=L?lin(T('Músicas'),L.musicas+(L.falhas?' ('+L.falhas+' '+T('falhas')+')':''))+lin(T('Duração'),Math.floor(L.seg/60)+' min '+(L.seg%60)+' s')+lin(T('Bateria'),L.bat_ini+'% → '+L.bat_fim+'%'+(L.carga?' ⚡':'')+(L.carga?'':' ('+(L.bat_ini-L.bat_fim)+'%)'))+lin(T('Temperatura'),L.temp_ini+' → '+L.temp_max+' °C')+lin(T('Estado térmico (máx.)'),L.termico)+lin(T('Configuração'),(L.rap?T('rápido'):T('normal'))+' '+L.rede_n+'/'+L.conv_n):'<tr><td>'+T('Sem lotes ainda.')+'</td></tr>';
    d.querySelector('#wffi').innerHTML=(j.fila_int||[]).length?(j.fila_int||[]).map(function(x){return '<div><b>'+x.id+'</b> '+x.titulo+'<br>'+x.st+(x.tent?' · tent. '+x.tent:'')+(x.alt?' · método '+x.alt:'')+(x.dur?' · '+Math.round(x.dur/60)+' min':'')+(x.espera?' · espera '+x.espera+'s':'')+' · info '+x.info+'s · dl '+x.dl+'s · conv '+x.conv+'s'+(x.vel?' · '+x.vel:'')+'</div>'}).join(''):T('Fila vazia.')}).catch(function(){})}

setLang(LANG,true);
})();
</script>
"""


def bloco():
    js = JS_TPL.replace("__DICT__", json.dumps(DICT, ensure_ascii=False)).replace("__PAD__", json.dumps(PADROES, ensure_ascii=False))
    return CSS + js
