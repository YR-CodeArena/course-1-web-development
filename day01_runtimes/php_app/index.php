<?php

header('Content-Type: application/json');
$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);

if ($path === '/health'){
    http_response_code(200);
    echo json_encode(['ok' => true]);
    exit;
}

if ($path === '/delay'){
    usleep(1500000);

    http_response_code(200);
    echo json_encode ([
        'ok' => true,
        'runtime' => 'php',
        'delayed_seconds' => 1.5
    ]);
    exit;
}

http_response_code(404);
echo json_encode(['error' => 'Not Found']);
