
#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <BLEDevice.h>
#include <BLEUtils.h>
#include <BLEAdvertising.h>

// ---------- PIN CONFIGURATION ----------
#define OLED_SDA   5
#define OLED_SCL   4
#define SOS_BUTTON 3

// ---------- OLED CONFIGURATION ----------
#define SCREEN_WIDTH  128
#define SCREEN_HEIGHT 64
#define OLED_RESET    -1

Adafruit_SSD1306 display(
  SCREEN_WIDTH,
  SCREEN_HEIGHT,
  &Wire,
  OLED_RESET
);

// ---------- BLE ----------
BLEAdvertising *advertising = nullptr;

// ---------- SOS STATE ----------
bool sosActive = false;
bool displayReady = false;

bool lastButtonReading = HIGH;
bool stableButtonState = HIGH;
bool buttonHeld = false;
bool cancelHandled = false;

unsigned long lastDebounceTime = 0;
unsigned long pressStartTime = 0;

const unsigned long DEBOUNCE_MS = 40;
const unsigned long CANCEL_HOLD_MS = 3000;

// ---------- DISPLAY ----------
void showStatus(const char *line1, const char *line2) {
  if (!displayReady) return;

  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);
  display.setCursor(0, 10);
  display.println("NOVA WEARABLE");

  display.drawLine(0, 23, 127, 23, SSD1306_WHITE);

  display.setTextSize(2);
  display.setCursor(0, 30);
  display.println(line1);

  display.setTextSize(1);
  display.setCursor(0, 54);
  display.println(line2);

  display.display();
}

// ---------- BLE ADVERTISEMENT ----------
void updateAdvertisement() {
  BLEAdvertisementData data;
  data.setName("NOVA-WEARABLE");

  String payload = "NOVA|SOS=";
  payload += sosActive ? "1" : "0";

  data.setManufacturerData(payload);

  advertising->stop();
  advertising->setAdvertisementData(data);
  advertising->start();

  Serial.print("Advertising: ");
  Serial.println(payload);
}

// ---------- SOS ----------
void activateSOS() {
  if (sosActive) return;

  sosActive = true;
  updateAdvertisement();
  showStatus("SOS ACTIVE", "Alert broadcasting");

  Serial.println("SOS ACTIVATED");
}

void cancelSOS() {
  if (!sosActive) return;

  sosActive = false;
  updateAdvertisement();
  showStatus("READY", "SOS cancelled");

  Serial.println("SOS CANCELLED");
}

// ---------- SETUP ----------
void setup() {
  Serial.begin(115200);
  delay(1500);

  pinMode(SOS_BUTTON, INPUT_PULLUP);

  Wire.begin(OLED_SDA, OLED_SCL);

  displayReady = display.begin(
    SSD1306_SWITCHCAPVCC,
    0x3C
  );

  if (displayReady) {
    showStatus("STARTING", "Initializing BLE");
  } else {
    Serial.println("OLED not detected at 0x3C");
  }

  BLEDevice::init("NOVA-WEARABLE");
  advertising = BLEDevice::getAdvertising();

  sosActive = false;
  updateAdvertisement();

  showStatus("READY", "Press SOS button");

  Serial.println("NOVA wearable ready");
  Serial.println("Short press: activate SOS");
  Serial.println("Hold 3 seconds: cancel active SOS");
}

// ---------- MAIN LOOP ----------
void loop() {
  bool reading = digitalRead(SOS_BUTTON);

  if (reading != lastButtonReading) {
    lastDebounceTime = millis();
    lastButtonReading = reading;
  }

  if (millis() - lastDebounceTime >= DEBOUNCE_MS) {
    if (reading != stableButtonState) {
      stableButtonState = reading;

      if (stableButtonState == LOW) {
        buttonHeld = true;
        cancelHandled = false;
        pressStartTime = millis();

        if (!sosActive) {
          activateSOS();
        }
      } else {
        buttonHeld = false;
        cancelHandled = false;
      }
    }
  }

  if (sosActive &&
      buttonHeld &&
      !cancelHandled &&
      millis() - pressStartTime >= CANCEL_HOLD_MS) {

    cancelSOS();
    cancelHandled = true;
  }

  delay(5);
}
