#include "mbedtls/aes.h"
#include "esp_heap_caps.h"

#define ITER 100
#define DATA_SIZE 32

mbedtls_aes_context ctx;

uint8_t key[32] = {0};
uint8_t nonce_counter[16];
uint8_t stream_block[16];

uint8_t input[DATA_SIZE] = "ESP32_AES_TEST_32_BYTES_DATA!!";
uint8_t output[DATA_SIZE];
uint8_t decrypted[DATA_SIZE];

void setup() {
  Serial.begin(115200);
  delay(2000);

  mbedtls_aes_init(&ctx);
  mbedtls_aes_setkey_enc(&ctx, key, 256);

  size_t ram_before = heap_caps_get_free_size(MALLOC_CAP_8BIT);

  Serial.println("algoritmo,iter,cifrado_us,descifrado_us,throughput_cifrado,throughput_descifrado");

  for (int i = 0; i < ITER; i++) {

    memset(nonce_counter, 0, 16);
    size_t nc_off = 0;

    unsigned long t1 = micros();
    mbedtls_aes_crypt_ctr(&ctx, DATA_SIZE, &nc_off, nonce_counter, stream_block, input, output);
    unsigned long t2 = micros();

    memset(nonce_counter, 0, 16);
    nc_off = 0;

    unsigned long t3 = micros();
    mbedtls_aes_crypt_ctr(&ctx, DATA_SIZE, &nc_off, nonce_counter, stream_block, output, decrypted);
    unsigned long t4 = micros();

    float th_c = (DATA_SIZE * 1000000.0) / (t2 - t1);
    float th_d = (DATA_SIZE * 1000000.0) / (t4 - t3);

    Serial.print("AES256-32,");
    Serial.print(i); Serial.print(",");
    Serial.print(t2 - t1); Serial.print(",");
    Serial.print(t4 - t3); Serial.print(",");
    Serial.print(th_c); Serial.print(",");
    Serial.println(th_d);
  }

  size_t ram_after = heap_caps_get_free_size(MALLOC_CAP_8BIT);

  Serial.print("RAM_TOTAL,");
  Serial.println(ram_before - ram_after);

  mbedtls_aes_free(&ctx);
}

void loop() {}
