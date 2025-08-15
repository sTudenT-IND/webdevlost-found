from openai import OpenAI
client = OpenAI(
    # Defaults to os.environ.get("OPENAI_API_KEY")
)
#include <Servo.h>
#include <SoftwareSerial.h>

Servo finger1, finger2, wrist;
SoftwareSerial BTSerial(10, 11); // RX, TX

void setup() {
  finger1.attach(9);
  finger2.attach(8);
  wrist.attach(7);
  BTSerial.begin(9600);
  Serial.begin(9600);
}

void loop() {
  if (BTSerial.available()) {
    String command = BTSerial.readString();
    if (command == "open hand") {
      finger1.write(0);
      finger2.write(0);
    } else if (command == "close hand") {
      finger1.write(90);
      finger2.write(90);
    } else if (command == "move left") {
      wrist.write(45);
    } else if (command == "move right") {
      wrist.write(135);
    }
  }
}







###part 3
#include <Servo.h>
#include <SoftwareSerial.h>

Servo finger1, finger2, wrist;
SoftwareSerial BTSerial(10, 11); // RX, TX

void setup() {
  finger1.attach(9);
  finger2.attach(8);
  wrist.attach(7);
  BTSerial.begin(9600);
  Serial.begin(9600);
}

void loop() {
  if (BTSerial.available()) {
    String command = BTSerial.readString();
    if (command == "write hello") {
      writeHello();
    } else if (command == "write name") {
      writeName();
    }
  }
}

void writeHello() {
  // Example movements to write "hello"
  finger1.write(45); // Move to starting position
  delay(500);
  finger1.write(90); // Draw 'h'
  delay(500);
  // Add more movements for 'e', 'l', 'l', 'o'
}

void writeName() {
  // Example movements to write a name
  finger1.write(45); // Move to starting position
  delay(500);
  finger1.write(90); // Draw first letter
  delay(500);
  // Add more movements for the rest of the name
}
