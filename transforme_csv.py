import csv
categories = {
    'images': {
        '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.ico', 
        '.tiff', '.tif', '.psd', '.ai', '.eps', '.raw', '.cr2', '.nef', 
        '.orf', '.sr2', '.heic', '.heif', '.avif', '.jfif', '.dng', '.jxl'
    },
    'documents': {
        '.pdf', '.doc', '.docx', '.txt', '.odt', '.md', '.pptx', '.ppt', 
        '.xls', '.xlsx', '.ods', '.csv', '.rtf', '.tex', '.wpd', '.pages', 
        '.numbers', '.key', '.odp', '.pub', '.indd', '.djvu', '.epub', 
        '.mobi', '.azw', '.azw3', '.fb2', '.cbr', '.cbz', '.oxps', '.xps'
    },
    'videos': {
        '.mp4', '.avi', '.mkv', '.mov', '.flv', '.wmv', '.webm', '.m4v', 
        '.mpg', '.mpeg', '.3gp', '.3g2', '.ogv', '.ts', '.vob', '.rm', 
        '.rmvb', '.asf', '.m2ts', '.mts', '.divx', '.f4v', '.swf', '.mxf'
    },
    'audio': {
        '.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a', '.opus', 
        '.ape', '.alac', '.aiff', '.aif', '.mid', '.midi', '.ra', '.ram', 
        '.amr', '.ac3', '.dts', '.tta', '.mka', '.spx', '.oga', '.mpc'
    },
    'archives': {
        '.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz', '.tgz', '.tbz2', 
        '.cab', '.iso', '.dmg', '.lzh', '.arj', '.ace', '.zipx', '.jar', 
        '.war', '.ear', '.apk', '.deb', '.rpm', '.pkg', '.z', '.lz', '.lzma'
    },
    'executables': {
        '.exe', '.bat', '.cmd', '.msi', '.app', '.deb', '.rpm', '.sh', 
        '.bin', '.run', '.apk', '.ipa', '.dmg', '.pkg', '.out', '.com', 
        '.vbs', '.vbe', '.js', '.wsf', '.gadget', '.application', '.jar'
    },
    'code': {
        '.py', '.js', '.java', '.c', '.cpp', '.cs', '.php', '.rb', '.go', 
        '.rs', '.swift', '.kt', '.scala', '.r', '.m', '.h', '.hpp', '.tsx', 
        '.jsx', '.vue', '.ts', '.pl', '.sh', '.bash', '.lua', '.dart', 
        '.asm', '.s', '.vb', '.vbs', '.f', '.f90', '.sql', '.html', '.htm', 
        '.css', '.scss', '.sass', '.less', '.xml', '.json', '.yaml', '.yml'
    },
    'fonts': {
        '.ttf', '.otf', '.woff', '.woff2', '.eot', '.fon', '.fnt', '.pfb', 
        '.pfm', '.afm', '.bdf', '.pcf', '.snf'
    },
    'databases': {
        '.db', '.sqlite', '.sqlite3', '.mdb', '.accdb', '.dbf', '.sql', 
        '.ora', '.frm', '.ibd', '.myd', '.myi', '.sdf', '.bak'
    },
    'web': {
        '.html', '.htm', '.css', '.js', '.php', '.asp', '.aspx', '.jsp', 
        '.cgi', '.pl', '.shtml', '.xhtml', '.rss', '.atom', '.cfm', '.scss'
    },
    'config': {
        '.ini', '.cfg', '.conf', '.config', '.properties', '.env', '.toml', 
        '.yaml', '.yml', '.json', '.xml', '.plist', '.reg'
    },
    'system': {
        '.dll', '.sys', '.drv', '.ocx', '.cpl', '.scr', '.ini', '.tmp', 
        '.log', '.bak', '.old', '.cache', '.dat', '.lock'
    },
    '3d_cad': {
        '.obj', '.fbx', '.dae', '.3ds', '.blend', '.stl', '.ply', '.max', 
        '.c4d', '.ma', '.mb', '.skp', '.dwg', '.dxf', '.step', '.stp', 
        '.iges', '.igs', '.gltf', '.glb', '.usd', '.usda', '.usdc'
    },
    'ebooks': {
        '.epub', '.mobi', '.azw', '.azw3', '.fb2', '.lit', '.prc', '.lrf', 
        '.cbr', '.cbz', '.cb7', '.cbt', '.djvu', '.ibooks'
    },
    'virtualisation': {
        '.vmdk', '.vdi', '.vhd', '.vhdx', '.qcow2', '.ova', '.ovf', '.hdd'
    }
}

with open('extensions.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['categorie', 'extension'])  # En-têtes
    
    for categorie, extensions in categories.items():
        for ext in extensions:
            writer.writerow([categorie, ext])