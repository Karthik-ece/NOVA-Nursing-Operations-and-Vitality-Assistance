
#include <Arduino.h>
#include <WiFi.h>
#include <PubSubClient.h>
#include <BLEDevice.h>
#include <BLEUtils.h>
#include <BLEScan.h>
#include <BLEAdvertisedDevice.h>

// ---------------- ROOM NODE ----------------
const char* ROOM_NODE_ID = "RN001";
const char* WEARABLE_ID = "W001";

// ---------------- WIFI ----------------
const char* WIFI_SSID = "karthi";
const char* WIFI_PASSWORD = "karthik123";

// ---------------- MQTT ----------------
const char* MQTT_BROKER = "10.109.156.98";
const int MQTT_PORT = 1883;
const char* MQTT_TOPIC = "nova/room_nodes/RN001";

WiFiClient wifiClient;
PubSubClient mqttClient(wifiClient);

BLEScan* scanner;

const int SCAN_TIME_SECONDS = 5;

bool wearableFound = false;
bool sosDetected = false;
int wearableRSSI = 0;

// ---------------- BLE CALLBACK ----------------
class WearableScanner : public BLEAdvertisedDeviceCallbacks {
  void onResult(BLEAdvertisedDevice device) override {

    // Read Manufacturer Data
    if (!device.haveManufacturerData()) {
      return;
    }

    String manufacturerData =
        device.getManufacturerData();

    String data = "";

    for (size_t i = 0; i < manufacturerData.length(); i++) {
      data += (char)manufacturerData[i];
    }

    data.trim();

    // Expected text: NOVA|SOS=0 or NOVA|SOS=1
    if (!data.startsWith("NOVA|SOS=")) {
      return;
    }

    String sosValue = data.substring(
        String("NOVA|SOS=").length()
    );

    // Accept only valid SOS values
    if (sosValue != "0" && sosValue != "1") {
      return;
    }

    wearableFound = true;
    sosDetected = (sosValue == "1");
    wearableRSSI = device.getRSSI();

    Serial.println("\n--- NOVA WEARABLE DETECTED ---");
    Serial.print("Manufacturer Data: ");
    Serial.println(data);

    Serial.print("Wearable ID: ");
    Serial.println(WEARABLE_ID);

    Serial.print("SOS Status: ");
    Serial.println(sosDetected ? "SOS ACTIVE" : "NORMAL");

    Serial.print("RSSI: ");
    Serial.println(wearableRSSI);

    if (sosDetected) {
      Serial.println("!!! EMERGENCY SOS DETECTED !!!");
    }

    Serial.println("------------------------------");
  }
};

// ---------------- WIFI CONNECTION ----------------
void connectWiFi() {
  if (WiFi.status() == WL_CONNECTED) {
    return;
  }

  Serial.println("Connecting to Wi-Fi...");

  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);

  int attempts = 0;

  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500);
    Serial.print(".");
    attempts++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWi-Fi connected!");
    Serial.print("Room Node IP: ");
    Serial.println(WiFi.localIP());
  } else {
    Serial.println("\nWi-Fi connection failed.");
  }
}

// ---------------- MQTT CONNECTION ----------------
void connectMQTT() {
  if (WiFi.status() != WL_CONNECTED ||
      mqttClient.connected()) {
    return;
  }

  Serial.println("Connecting to MQTT broker...");

  String clientId = "NOVA_" + String(ROOM_NODE_ID);

  if (mqttClient.connect(clientId.c_str())) {
    Serial.println("MQTT connected!");
  } else {
    Serial.print("MQTT connection failed. State: ");
    Serial.println(mqttClient.state());
  }
}

// ---------------- PUBLISH DATA ----------------
void publishData() {
  if (!mqttClient.connected()) {
    Serial.println("MQTT unavailable; cannot publish.");
    return;
  }

  String event = "NORMAL";

  if (wearableFound && sosDetected) {
    event = "SOS";
  }

  String payload = "{";
  payload += "\"room_node_id\":\"";
  payload += ROOM_NODE_ID;
  payload += "\",\"wearables\":[";

  if (wearableFound) {
    payload += "{";
    payload += "\"wearable_id\":\"";
    payload += WEARABLE_ID;
    payload += "\",\"event\":\"";
    payload += event;
    payload += "\",\"sos\":";
    payload += (sosDetected ? "true" : "false");
    payload += ",\"rssi\":";
    payload += String(wearableRSSI);
    payload += "}";
  }

  payload += "]}";

  bool published = mqttClient.publish(
      MQTT_TOPIC,
      payload.c_str()
  );

  Serial.println("\n--- MQTT DATA ---");
  Serial.println(payload);

  if (published) {
    Serial.println("MQTT publish successful.");
  } else {
    Serial.println("MQTT publish failed.");
  }
}

// ---------------- SETUP ----------------
void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println("\n================================");
  Serial.println(" NOVA ROOM NODE");
  Serial.println(" ESP32 DevKit V1");
  Serial.println("================================");

  // BLE scanner setup
  BLEDevice::init("");

  scanner = BLEDevice::getScan();
  scanner->setAdvertisedDeviceCallbacks(
      new WearableScanner()
  );

  scanner->setActiveScan(true);
  scanner->setInterval(100);
  scanner->setWindow(99);

  Serial.println("BLE scanner ready.");

  // Network setup
  WiFi.mode(WIFI_STA);
  connectWiFi();

  mqttClient.setServer(MQTT_BROKER, MQTT_PORT);
  mqttClient.setBufferSize(512);

  connectMQTT();

  Serial.println("Room node ready.");
}

// ---------------- MAIN LOOP ----------------
void loop() {
  connectWiFi();
  connectMQTT();
  mqttClient.loop();

  // Reset status before each scan
  wearableFound = false;
  sosDetected = false;
  wearableRSSI = 0;

  Serial.println("\nScanning for NOVA wearable...");

  BLEScanResults* results =
      scanner->start(SCAN_TIME_SECONDS, false);

  Serial.print("Devices scanned: ");

  if (results != nullptr) {
    Serial.println(results->getCount());
  } else {
    Serial.println("Scan completed.");
  }

  scanner->clearResults();

  if (!wearableFound) {
    Serial.println("NOVA wearable not detected.");
  }

  connectWiFi();
  connectMQTT();
  mqttClient.loop();

  publishData();

  delay(500);
}
