<?php
require_once __DIR__ . '/db.php';

header('Content-Type: application/json');

$docs_dir = __DIR__ . '/../storage/documents';
$documents = [];

if (is_dir($docs_dir)) {
    $files = scandir($docs_dir);
    foreach ($files as $file) {
        if ($file === '.' || $file === '..' || substr($file, 0, 1) === '.') continue;
        $path = $docs_dir . '/' . $file;
        $documents[] = [
            'id' => 'DOC-' . substr(md5($file), 0, 6),
            'filename' => $file,
            'size_bytes' => filesize($path),
            'size_kb' => round(filesize($path) / 1024, 1),
            'sha256' => hash_file('sha256', $path),
            'download_url' => 'storage/documents/' . rawurlencode($file)
        ];
    }
}

echo json_encode($documents);
