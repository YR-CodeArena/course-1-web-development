<?php

require __DIR__ . '/vendor/autoload.php';

use GuzzleHttp\Client;

$client = new Client(['timeout' => 10.0]);
$response = $client->get('http://localhost:8001/products');

// Decode envelope and extract the 'data' array
$payload = json_decode((string) $response->getBody(), true);
$products = $payload['data'] ?? [];

$expensive = array_filter($products, fn($item) => $item['price'] > 50);

echo "ID  | Title                               | Price\n";
echo "----+-------------------------------------+---------\n";

foreach ($expensive as $item) {
    $id = str_pad((string) $item['id'], 3);
    $title = str_pad(substr($item['name'], 0, 35), 35);
    $price = str_pad('$' . number_format((float) $item['price'], 2), 8, ' ', STR_PAD_LEFT);
    echo "{$id} | {$title} | {$price}\n";
}

echo "\nTotal items over $50: " . count($expensive) . "\n";
