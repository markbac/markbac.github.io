workspace "Air sensor" "A battery-powered air sensor and its cloud service." {

    model {
        # People and other systems
        resident = person "Resident" "Wants to know if the air at home is healthy."
        installer = person "Installer" "Sets up the sensor."
        hub = softwareSystem "Home hub" "Runs the heating and the fans." "External"
        push = softwareSystem "Phone notifications" "Delivers messages to phones." "External"

        # The device
        sensor = softwareSystem "Air sensor" "Measures temperature, humidity and air quality." {
            flash = container "Flash memory" "Settings, keys, unsent readings and the next update." "LittleFS" "Database"
            firmware = container "Firmware" "Measures the air, sends readings, installs updates." "C, FreeRTOS on ESP32-S3" {
                power = component "Power manager" "Decides when to sleep and when to wake." "task"
                sampler = component "Sampler" "Takes readings and averages them." "task"
                mqtt = component "MQTT client" "Sends readings and receives commands." "task"
                settings = component "Settings store" "The only way to read or change settings." "library"
            }
        }

        # The cloud service
        cloud = softwareSystem "Cloud service" "Stores readings and sends alerts." {
            broker = container "Message broker" "Keeps a connection to every sensor." "MQTT"
            worker = container "Reading service" "Checks readings and stores them." "Go"
            alerts = container "Alert service" "Decides when to tell somebody." "Go"
            readings = container "Readings" "Every reading, by time." "TimescaleDB" "Database"
            api = container "API" "Answers the app." "GraphQL"
            app = container "Phone app" "Shows charts and alerts." "Flutter"
        }

        # Who talks to whom. Structurizr works out the arrows between the bigger boxes from these.
        installer -> firmware "Sets up" "Bluetooth"
        resident -> app "Sees charts, changes settings"
        app -> api "Asks for data" "HTTPS"
        api -> readings "Reads history" "SQL"
        broker -> worker "Passes on readings" "queue"
        worker -> readings "Stores" "SQL"
        worker -> alerts "Reports each reading" "queue"
        alerts -> push "Sends alerts" "HTTPS"
        push -> resident "Shows alerts"

        # Inside the firmware
        power -> sampler "Time to measure" "event"
        sampler -> mqtt "Hands over readings" "queue"
        mqtt -> broker "Sends readings" "MQTT over TLS"
        mqtt -> hub "Sends readings" "Matter"
        mqtt -> settings "Changes a setting" "function call"
        settings -> flash "Reads and writes" "LittleFS"

        # Where it all runs
        live = deploymentEnvironment "Live" {
            deploymentNode "Home" {
                deploymentNode "Sensor board" "ESP32-S3" {
                    containerInstance firmware
                    containerInstance flash
                }
                deploymentNode "Phone" {
                    containerInstance app
                }
            }
            deploymentNode "Cloud provider" {
                deploymentNode "Containers" {
                    containerInstance broker
                    containerInstance worker
                    containerInstance alerts
                    containerInstance api
                }
                deploymentNode "Managed database" {
                    containerInstance readings
                }
            }
        }
    }

    views {
        systemContext sensor "Context" "The sensor and what's around it." {
            include *
            autoLayout lr
        }
        container sensor "Device" "The parts of the sensor." {
            include *
            autoLayout lr
        }
        container cloud "Cloud" "The parts of the cloud service." {
            include *
            autoLayout lr
        }
        component firmware "Firmware" "The main pieces of the firmware." {
            include *
            autoLayout lr
        }
        deployment * live "Deployment" "Where each part runs." {
            include *
            autoLayout lr
        }

        styles {
            element "Person" {
                shape Person
            }
            element "Database" {
                shape Cylinder
            }
            element "External" {
                background #999999
                color #ffffff
            }
        }
    }
}
