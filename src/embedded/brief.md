# Embedded Roadmap: đề cương

Người đọc: developer phần mềm Việt Nam (web, backend) muốn học lập trình nhúng từ đầu, chưa học điện tử bài bản. Mục tiêu: đủ để xin vị trí fresher hoặc intern firmware, hoặc tự làm thiết bị IoT.
Phần cứng chuẩn của roadmap (mọi ví dụ và thực hành dựa trên đây):
- STM32 Nucleo-F446RE: Cortex-M4 có FPU, tối đa 180 MHz, 512 KB flash, 128 KB SRAM, 3,3 V, có ST-LINK tích hợp (nạp, debug, cổng COM ảo nối USART2 ở PA2/PA3), LED người dùng LD2 ở PA5, nút B1 ở PC13, có 2 bộ điều khiển CAN (cần transceiver ngoài, ví dụ SN65HVD230 chạy 3,3 V). Tài liệu: datasheet STM32F446xx, reference manual RM0390, user manual board UM1724.
- ESP32 DevKit (Wi-Fi, BLE) với ESP-IDF hoặc Arduino cho phần không dây và IoT.
- Raspberry Pi cho embedded Linux.
- Đồ đo: đồng hồ vạn năng, logic analyzer 8 kênh giá rẻ dùng với PulseView/sigrok; oscilloscope là tùy chọn.
Code: C (C11). Escape `<`, `>`, `&` trong code (rất nhiều `#include <...>` và `<<`). Ưu tiên ví dụ thanh ghi cùng CMSIS để hiểu bản chất, kèm phiên bản HAL khi cần. Công cụ: arm-none-eabi-gcc, Make hoặc CMake, OpenOCD hoặc STM32CubeProgrammer, GDB, STM32CubeIDE và CubeMX.
Tính toán phải đúng đơn vị và có phép tính (điện trở, tần số, baud, dòng, tuổi thọ pin). Số liệu chip lấy từ tài liệu ST; nếu không chắc thì viết "xem bảng ... trong datasheet" thay vì đoán.
Không ghi giá linh kiện hay mức lương cụ thể.
Sơ đồ đặc thù: dạng sóng tín hiệu dùng `polyline.line` (hoặc `.line.hl`) với `line.axis` và nhãn `text.tick`; mạch điện vẽ bằng node không icon và cạnh `path.e`, không cần ký hiệu điện chuẩn.
Mỗi mục có khối `callout lab` "Thực hành" (xem CONVENTIONS mục 2), ghi rõ cần linh kiện gì.

Ký hiệu: Cốt lõi = phải có; Bài toán = gợi ý cho khối problem (có số); Sơ đồ = gợi ý; Thực hành = gợi ý khối lab; Liên kết = mục nên link (SD, Backend, Security: href `../<slug>/index.html#t-x-y`).

## Tầng 1. Điện tử và nền tảng

### 1-1 Bản đồ embedded (A)
- Cốt lõi: hệ nhúng là gì; MCU, MPU, SoC; bare-metal, RTOS, embedded Linux; các mảng (IoT, ô tô, điện tử tiêu dùng, công nghiệp, y tế); khác biệt với lập trình web (tài nguyên rất ít, ràng buộc thời gian thực, không có hệ điều hành, lỗi phần cứng, debug khó); bản đồ roadmap; bộ kit khởi đầu.
- Bài toán: chọn nền tảng cho 3 sản phẩm (nhiệt kế chạy pin 1 năm, camera nhận diện biển số, bộ điều khiển cửa cuốn có Wi-Fi), có lý do.
- Sơ đồ: phổ từ MCU tới MPU; các lớp phần mềm trong thiết bị.
- Thực hành: cài STM32CubeIDE, tạo project và chạy blink LD2 trên Nucleo.

### 1-2 Điện cơ bản cho lập trình viên (A)
- Cốt lõi: điện áp, dòng điện, điện trở, định luật Ohm, công suất; nối tiếp, song song, cầu chia áp; LED và điện trở hạn dòng; mức logic 3,3 V và 5 V, chuyển mức; điện trở kéo lên, kéo xuống, đầu vào thả nổi; dòng tối đa của chân GPIO (xem datasheet); tụ lọc nguồn; nối GND chung.
- Bài toán: tính điện trở cho LED đỏ (Vf khoảng 2 V, 10 mA) từ chân 3,3 V; nối nút nhấn dùng pull-up nội; đưa tín hiệu 5 V của cảm biến vào MCU 3,3 V bằng cầu chia áp (tính hai điện trở).
- Sơ đồ: mạch LED; nút nhấn có pull-up; cầu chia áp.
- Thực hành: đo điện áp và dòng bằng đồng hồ vạn năng trên breadboard.
- Liên kết: 1-4.

### 1-3 Đọc datasheet, reference manual và schematic (A)
- Cốt lõi: các loại tài liệu (datasheet: thông số điện và sơ đồ chân; reference manual RM0390: thanh ghi ngoại vi; errata; application note; user manual UM1724 của board); cách tìm nhanh: absolute maximum ratings, electrical characteristics, timing; ký hiệu schematic cơ bản; đọc schematic board Nucleo để biết LD2 nối PA5.
- Bài toán: từ datasheet của một cảm biến nhiệt độ độ ẩm I2C phổ biến, tìm điện áp hoạt động, địa chỉ I2C, tốc độ bus, thời gian đo, công thức đổi giá trị thô sang độ C.
- Sơ đồ: cấu trúc một datasheet và chỗ tìm từng loại thông tin.
- Thực hành: tìm trong RM0390 địa chỉ cơ sở của GPIOA và offset của thanh ghi ODR, BSRR.

### 1-4 Đồ nghề và đo lường (A)
- Cốt lõi: breadboard, dây cắm, nguồn; đồng hồ vạn năng (đo áp, đo dòng mắc nối tiếp, đo thông mạch); logic analyzer để xem UART, I2C, SPI; oscilloscope khi cần xem dạng sóng analog; nguồn bàn có giới hạn dòng; hàn cơ bản; an toàn (tĩnh điện, ngắn mạch, không đụng điện lưới 220 V).
- Bài toán: lập danh sách đồ nghề cho người mới theo thứ tự ưu tiên (giai đoạn 1, 2, 3) và tiêu chí quyết định khi nào cần mua oscilloscope.
- Sơ đồ: bàn làm việc: máy tính, board, logic analyzer, cảm biến.
- Thực hành: dùng logic analyzer bắt tín hiệu UART khi board gửi chuỗi "hello".
- Liên kết: 4-1.

### 1-5 Số học máy: nhị phân, hex, phép bit, endianness (A)
- Cốt lõi: nhị phân, hex, bù hai, tràn số; phép bit (&, |, ^, ~, <<, >>) và các mẫu đặt, xóa, đảo, kiểm tra bit; mask và shift để đọc một trường bit; endianness (Cortex-M chạy little-endian), thứ tự byte trên giao thức truyền; fixed-point (Q15) khi không có FPU; F446 có FPU số thực đơn.
- Bài toán: cảm biến trả 2 byte 0x0A 0x3C theo big-endian, giá trị 12 bit căn trái, mỗi bước 0,0625 °C: tính nhiệt độ từng bước. Đặt bit 5 của thanh ghi mà không ảnh hưởng bit khác.
- Sơ đồ: thanh ghi 32 bit chia thành các trường.
- Thực hành: viết macro đặt, xóa, đọc trường bit và test trên máy tính.

## Tầng 2. C cho embedded

### 2-1 C cho embedded (A)
- Cốt lõi: kiểu độ rộng cố định trong stdint.h; signed, unsigned và integer promotion; con trỏ, mảng, con trỏ tới thanh ghi; struct, union, bit-field (và vì sao không nên dùng bit-field cho thanh ghi); volatile (thanh ghi, biến dùng chung với ngắt); const; static (phạm vi và thời gian sống); macro và inline; hạn chế cấp phát động.
- Bài toán: biến cờ được đặt trong ngắt nhưng vòng lặp main không bao giờ thấy thay đổi khi bật -O2. Giải thích và sửa; nêu thêm vì sao volatile không đủ cho biến nhiều byte (cần tắt ngắt hoặc thao tác nguyên tử).
- Sơ đồ: trình biên dịch giữ biến trong thanh ghi CPU.
- Thực hành: viết ring buffer bằng C và test trên máy tính.

### 2-2 Bộ nhớ và linker (A)
- Cốt lõi: flash và RAM; các section .text, .rodata, .data (giá trị đầu nằm trong flash, copy sang RAM lúc khởi động), .bss (xóa về 0), stack, heap; startup code (reset handler copy .data, xóa .bss, gọi main); linker script; map file để biết ai chiếm bộ nhớ; tràn stack và cách phát hiện (tô mẫu stack, MPU); tránh heap trong hệ chạy lâu năm vì phân mảnh.
- Bài toán: firmware hết 128 KB RAM. Đọc map file thấy buffer 64 KB, stack 8 KB, thư viện printf, bảng font... Tìm chỗ tiết kiệm và tính lại.
- Sơ đồ: bản đồ bộ nhớ flash và RAM.
- Thực hành: build rồi đọc map file, xem kích thước bằng arm-none-eabi-size.

### 2-3 Toolchain, build và debug (A)
- Cốt lõi: cross-compiler arm-none-eabi-gcc; các bước tiền xử lý, biên dịch, hợp dịch, liên kết ra .elf rồi .bin hoặc .hex; Makefile và CMake; nạp qua ST-LINK (STM32CubeProgrammer, OpenOCD); debug bằng GDB (breakpoint, watchpoint, xem thanh ghi, xem stack); SWD; in log qua UART, SWO hoặc semihosting.
- Bài toán: HardFault xảy ra ngẫu nhiên. Dùng GDB và các thanh ghi lỗi (CFSR, HFSR, MMFAR, BFAR) cùng stack frame để tìm dòng code gây lỗi.
- Sơ đồ: chuỗi build; máy tính, ST-LINK, MCU qua SWD.
- Thực hành: build blink bằng Makefile, nạp bằng OpenOCD, đặt breakpoint bằng GDB.

### 2-4 Thanh ghi, CMSIS và HAL (A)
- Cốt lõi: memory-mapped I/O và địa chỉ cơ sở ngoại vi; phải bật clock ngoại vi trong RCC trước khi dùng; cấu hình GPIO bằng thanh ghi (MODER, OTYPER, ODR, BSRR, và vì sao ghi BSRR là nguyên tử); header CMSIS; HAL và LL của ST; khi nào dùng HAL, khi nào viết thanh ghi; Zephyr và Arduino là các lớp trừu tượng khác.
- Bài toán: viết blink PA5 bằng thanh ghi trực tiếp; so sánh kích thước code và độ dễ đọc với bản HAL.
- Sơ đồ: các lớp trừu tượng từ thanh ghi tới ứng dụng.
- Thực hành: blink bằng thanh ghi, không dùng HAL.

### 2-5 Viết C an toàn và đáng tin cậy (A)
- Cốt lõi: undefined behavior hay gặp (tràn số có dấu, truy cập ngoài mảng, biến chưa khởi tạo, dịch bit quá độ rộng, vi phạm strict aliasing); MISRA C (mục đích và vài quy tắc ví dụ); phân tích tĩnh (cppcheck, clang-tidy); bật -Wall -Wextra và coi warning là lỗi; assert và lập trình phòng thủ; review code firmware.
- Bài toán: soi đoạn code khoảng 30 dòng có 5 lỗi undefined behavior hoặc rủi ro, sửa từng lỗi.
- Sơ đồ: luồng kiểm tra tĩnh trong quy trình build.
- Thực hành: chạy cppcheck trên dự án của bạn.

## Tầng 3. Ngoại vi vi điều khiển

### 3-1 Bên trong vi điều khiển ARM Cortex-M (B)
- Cốt lõi: lõi Cortex-M4 (thanh ghi, chế độ Thread và Handler); bus AHB và APB; cây clock (HSI, HSE, PLL); reset và quá trình boot (vector table, chân BOOT0); SysTick; các ngoại vi chính của F446.
- Bài toán: cấu hình PLL từ HSE 8 MHz (trên Nucleo lấy từ MCO của ST-LINK) lên 180 MHz: chọn M = 4 để đầu vào VCO 2 MHz, N = 180 để VCO 360 MHz, P = 2 để SYSCLK 180 MHz; chia APB1 cho 4 (45 MHz) và APB2 cho 2 (90 MHz) vì giới hạn tối đa; nhắc cần bật over-drive và đặt flash wait state (tra bảng trong RM0390).
- Sơ đồ: sơ đồ khối MCU; cây clock đơn giản hóa.
- Thực hành: xem và chỉnh cây clock trong CubeMX.

### 3-2 GPIO và ngắt (B)
- Cốt lõi: các chế độ GPIO (input, output push-pull và open-drain, alternate function, analog), tốc độ chân; polling và interrupt; NVIC, mức ưu tiên, EXTI; ISR phải ngắn, đặt cờ volatile, xử lý trong main; chống rung nút bằng thời gian; ngắt lồng nhau và độ trễ ngắt.
- Bài toán: nút bấm rung 5–10 ms sinh 6 ngắt cho một lần nhấn. Thiết kế chống rung bằng SysTick 1 ms; tính thời gian chờ hợp lý.
- Sơ đồ: dạng sóng nút bị rung; luồng xử lý ngắt.
- Thực hành: nút B1 (PC13) đảo LED bằng ngắt EXTI.

### 3-3 Timer, PWM và input capture (B)
- Cốt lõi: timer đếm, prescaler (PSC), auto-reload (ARR) và công thức tần số; PWM và duty cycle (CCR); input capture để đo tần số và độ rộng xung; chế độ encoder; ngắt timer định kỳ thay cho delay. Trên F446, timer clock bằng 2 lần clock APB khi bộ chia APB khác 1 (90 MHz cho timer trên APB1 ở cấu hình 180 MHz).
- Bài toán: tạo PWM 20 kHz cho động cơ từ timer clock 90 MHz với độ phân giải duty cao nhất: tính PSC và ARR. Tạo xung servo 50 Hz, độ rộng 1–2 ms.
- Sơ đồ: bộ đếm răng cưa, ngưỡng CCR và dạng sóng PWM tương ứng.
- Thực hành: chỉnh độ sáng LED bằng PWM.

### 3-4 ADC, DAC và lọc tín hiệu (B)
- Cốt lõi: độ phân giải 12 bit, điện áp tham chiếu, đổi giá trị số ra điện áp; sampling time và trở kháng nguồn tín hiệu; định lý Nyquist và aliasing; chế độ scan, continuous kết hợp DMA; nhiễu và lọc (trung bình trượt, lọc IIR bậc một y = y + α(x − y)); DAC.
- Bài toán: đọc tín hiệu 0–3,3 V bằng ADC 12 bit: mỗi bước bao nhiêu mV; đo dòng qua điện trở shunt 0,1 Ω có khuếch đại; chọn α cho bộ lọc khi lấy mẫu 1 kHz.
- Sơ đồ: tín hiệu nhiễu và sau khi lọc.
- Thực hành: đọc biến trở và in giá trị qua UART.

### 3-5 DMA (B)
- Cốt lõi: DMA là gì, vì sao giải phóng CPU; stream và channel trên F4 (DMA1, DMA2); ngoại vi sang bộ nhớ và ngược lại; circular mode; ngắt nửa và đầy bộ đệm, double buffering; F4 không có data cache nên không lo cache coherency như dòng M7; tính tải CPU tiết kiệm được.
- Bài toán: nhận UART 921.600 baud liên tục (8N1). Tính số byte mỗi giây, số ngắt mỗi giây nếu ngắt theo từng byte, thiết kế DMA circular kết hợp ngắt idle line.
- Sơ đồ: đường dữ liệu khi CPU chép và khi DMA chép; double buffer.
- Thực hành: ADC kết hợp DMA circular.

### 3-6 Watchdog, chế độ ngủ và năng lượng (B)
- Cốt lõi: IWDG và WWDG, "cho chó ăn" ở đúng chỗ (không đặt trong ngắt timer); các chế độ tiết kiệm năng lượng của STM32 (Sleep, Stop, Standby); nguồn đánh thức; tuổi thọ pin bằng dung lượng chia dòng trung bình; duty cycling; tắt ngoại vi không dùng; đo dòng thật.
- Bài toán: thiết bị chạy 2 pin AA (khoảng 2.500 mAh) đo mỗi 10 phút: ngủ 5 µA, đo 3 mA trong 50 ms, gửi LoRa 40 mA trong 1 s. Tính dòng trung bình và tuổi thọ lý thuyết, nêu các yếu tố làm thực tế ngắn hơn.
- Sơ đồ: biểu đồ dòng điện theo thời gian.
- Thực hành: đưa MCU vào Stop mode, đánh thức bằng nút.

## Tầng 4. Giao tiếp

### 4-1 UART và debug qua cổng nối tiếp (B)
- Cốt lõi: khung UART (start bit, data, parity, stop bit), baud rate và sai số baud cho phép; TX nối RX chéo, GND chung; mức TTL, RS-232, RS-485 (công nghiệp, Modbus RTU); ring buffer khi nhận; khung tin có header, độ dài, CRC để tách gói; chuyển hướng printf ra UART.
- Bài toán: thiết kế khung lệnh giữa máy tính và board dạng [0xAA][len][cmd][data][CRC16]; cách xử lý khi mất byte và đồng bộ lại.
- Sơ đồ: dạng sóng khung UART của ký tự 'A' (0x41), bit thấp gửi trước.
- Thực hành: gửi nhận lệnh qua cổng COM ảo của ST-LINK (USART2).

### 4-2 I2C và SPI (B)
- Cốt lõi: I2C: hai dây SDA, SCL open-drain có điện trở kéo lên, địa chỉ 7 bit, start và stop, ACK và NACK, tốc độ 100 và 400 kHz, clock stretching, bus bị treo và cách gỡ; SPI: bốn dây, CPOL và CPHA (mode 0–3), chip select, song công, nhanh hơn; chọn bus nào; đọc thanh ghi cảm biến.
- Bài toán: 4 cảm biến I2C cùng địa chỉ: các cách giải (chân chọn địa chỉ, bộ dồn kênh I2C). Tính thời gian đọc 6 byte ở 400 kHz kể cả byte địa chỉ và bit ACK.
- Sơ đồ: giao dịch I2C ghi địa chỉ thanh ghi rồi đọc; dạng sóng SPI mode 0.
- Thực hành: đọc một cảm biến I2C và xem giao dịch bằng logic analyzer.

### 4-3 CAN bus (B)
- Cốt lõi: vì sao xe hơi dùng CAN; cặp dây vi sai CAN_H và CAN_L, điện trở kết cuối 120 Ω ở hai đầu bus; khung (ID 11 hoặc 29 bit, DLC, dữ liệu 0–8 byte, CRC, ACK); phân xử theo ID (bit dominant là 0 nên ID nhỏ thắng); bit timing; trạng thái lỗi error active, error passive, bus-off; CAN FD (tối đa 64 byte); bộ lọc ID; transceiver; công cụ USB-CAN và SocketCAN trên Linux (candump, cansend).
- Bài toán: 3 node gửi ID 0x100, 0x0F0, 0x200 cùng lúc: ai thắng và vì sao (xét từng bit). Tính tải bus 500 kbit/s với 20 loại message chu kỳ 10 ms, mỗi khung chuẩn 8 byte (khoảng 111 bit chưa tính bit stuffing, nêu cả trường hợp xấu nhất có bit stuffing).
- Sơ đồ: bus có hai điện trở kết cuối; phân xử từng bit.
- Thực hành: chạy CAN ở loopback mode trên F446, không cần transceiver.

### 4-4 Kết nối không dây: BLE, Wi-Fi, LoRa (B)
- Cốt lõi: so sánh tầm xa, tốc độ, năng lượng; BLE (advertising, GATT với service và characteristic); Wi-Fi trên ESP32 (station, access point, provisioning); LoRa và LoRaWAN (tầm xa, tốc độ thấp, giới hạn thời gian phát; băng AS923 thường dùng ở Việt Nam, nhắc kiểm tra quy định tần số hiện hành); NB-IoT và LTE-M; chọn theo bài toán.
- Bài toán: cảm biến độ ẩm đất cho vườn 5 ha, không có Wi-Fi, chạy pin. Chọn công nghệ và giải thích.
- Sơ đồ: các công nghệ đặt trên trục tầm xa và tốc độ.
- Thực hành: ESP32 kết nối Wi-Fi và gửi HTTP POST.

### 4-5 Giao thức IoT và cập nhật từ xa (B)
- Cốt lõi: MQTT (broker, topic, QoS 0/1/2, retained message, last will, keep-alive); CoAP ở mức khái niệm; HTTP; định dạng dữ liệu (JSON, CBOR, protobuf); bảo mật kết nối (TLS, chứng chỉ riêng cho từng thiết bị); OTA (tải, kiểm tra chữ ký, phân vùng A/B, rollback); quản lý đội thiết bị.
- Bài toán: 2.000 thiết bị, mỗi thiết bị gửi một bản tin mỗi 30 giây. Tính số message mỗi giây, băng thông với JSON 200 byte và CBOR 60 byte; thiết kế cây topic.
- Sơ đồ: thiết bị, broker, backend; OTA với hai phân vùng.
- Thực hành: ESP32 publish MQTT lên Mosquitto chạy bằng Docker.
- Liên kết: SD 3-3.

## Tầng 5. RTOS và kiến trúc firmware

### 5-1 Super loop, máy trạng thái và kiến trúc firmware (C)
- Cốt lõi: super loop và giới hạn; máy trạng thái (switch-case, bảng chuyển trạng thái); kiến trúc hướng sự kiện với hàng đợi sự kiện; các lớp HAL, driver, ứng dụng; code không chặn (không dùng delay chờ); tách logic để test trên máy tính.
- Bài toán: máy bán nước tự động (nhận tiền, chọn món, trả hàng, hết hàng, lỗi). Thiết kế máy trạng thái và bảng chuyển trạng thái.
- Sơ đồ: máy trạng thái.
- Thực hành: đèn giao thông bằng máy trạng thái không chặn.

### 5-2 RTOS và FreeRTOS (C)
- Cốt lõi: khi nào cần RTOS; task, stack riêng mỗi task, các trạng thái task; scheduler ưu tiên có chiếm quyền, chia thời gian; tick; vTaskDelay và vTaskDelayUntil; idle task; các heap của FreeRTOS (heap_4); RTOS khác (Zephyr, Eclipse ThreadX).
- Bài toán: 4 task (đọc cảm biến 100 Hz, vòng điều khiển 1 kHz, giao tiếp, giao diện). Gán ưu tiên, ước stack, kiểm tra khả thi bằng hệ số sử dụng CPU theo Rate Monotonic, U ≤ n(2^(1/n) − 1).
- Sơ đồ: timeline các task chạy và bị chiếm quyền.
- Thực hành: FreeRTOS với 2 task nháy LED theo hai chu kỳ khác nhau.

### 5-3 Đồng bộ trong RTOS (C)
- Cốt lõi: race condition giữa task với task và giữa task với ISR; critical section; queue là cách chính để truyền dữ liệu; semaphore nhị phân và đếm; mutex và kế thừa ưu tiên; đảo ưu tiên (sự cố Mars Pathfinder 1997); deadlock; các API FromISR; event group, task notification.
- Bài toán: task đọc cảm biến I2C và task hiển thị dùng chung bus. Thiết kế bằng mutex; phân tích tình huống đảo ưu tiên khi có thêm task ưu tiên trung bình.
- Sơ đồ: timeline đảo ưu tiên.
- Thực hành: chuyển dữ liệu từ ISR của UART sang task bằng queue.

### 5-4 Bootloader và cập nhật firmware (C)
- Cốt lõi: trình tự khởi động; bootloader ROM của ST (system memory, nạp qua UART hoặc DFU); tự viết bootloader: chia vùng flash, nhảy sang ứng dụng (đặt MSP, VTOR, gọi reset handler); cập nhật an toàn: A/B hoặc bootloader kèm vùng tải, kiểm tra CRC hoặc chữ ký, cờ xác nhận, rollback; xóa flash theo sector (F446: 4 sector 16 KB, 1 sector 64 KB, 3 sector 128 KB).
- Bài toán: chia 512 KB flash của F446 cho bootloader và ứng dụng theo hai phương án (A/B, hoặc ứng dụng kèm vùng tải). Chú ý sector không đều.
- Sơ đồ: bản đồ phân vùng flash; luồng cập nhật.
- Thực hành: bootloader nhảy sang ứng dụng đặt tại 0x08008000.

## Tầng 6. Nâng cao và chuyên ngành

### 6-1 Embedded Linux (C)
- Cốt lõi: khi nào cần Linux; các thành phần (bootloader U-Boot, kernel, device tree, root filesystem); Buildroot và Yocto; cross-compile; driver và userspace (sysfs, /dev, libgpiod); Raspberry Pi để học; giao tiếp với MCU qua UART hoặc SPI.
- Bài toán: gateway thu dữ liệu từ 20 node CAN hoặc RS-485 rồi đẩy lên cloud. Chọn MCU hay Linux; thiết kế phần mềm gateway.
- Sơ đồ: chuỗi khởi động; kiến trúc phần mềm gateway.
- Thực hành: điều khiển GPIO của Raspberry Pi bằng libgpiod.

### 6-2 Embedded trong ô tô (C)
- Cốt lõi: ECU; mạng trong xe (CAN, LIN, FlexRay, Automotive Ethernet); AUTOSAR Classic (BSW, RTE, SWC) và Adaptive; chẩn đoán UDS (ISO 14229) và OBD-II; an toàn chức năng ISO 26262 và các mức ASIL A–D ở mức khái niệm; MISRA, ASPICE; công cụ phổ biến trong ngành ở mức giới thiệu. Không nêu tên công ty tuyển dụng cụ thể.
- Bài toán: đọc vòng tua động cơ qua OBD-II: request mode 01 PID 0x0C, response 2 byte A, B, công thức (256 × A + B) / 4. Tính với A = 0x1A, B = 0xF8.
- Sơ đồ: mạng trong xe với gateway; các lớp AUTOSAR.
- Thực hành: tạo vcan0 với SocketCAN trên Linux, dùng cansend và candump.
- Liên kết: 4-3.

### 6-3 Test và debug firmware (C)
- Cốt lõi: unit test trên máy tính (Unity, CppUTest, Ceedling) nhờ tách phần cứng sau interface; mock thanh ghi hoặc HAL; test trên phần cứng (hardware-in-the-loop); CI cho firmware (build, test trên máy tính, phân tích tĩnh); debug: HardFault handler in thanh ghi lỗi, trace (SWO/ITM, SEGGER RTT), logic analyzer; ghi log lỗi vào flash.
- Bài toán: hàm xử lý khung UART lỗi ngẫu nhiên ở hiện trường. Tách logic, viết test tái hiện bằng dữ liệu đã ghi lại.
- Sơ đồ: kiến trúc tách phần cứng để test.
- Thực hành: viết test Unity cho ring buffer.
- Liên kết: 2-5.

### 6-4 Bảo mật thiết bị nhúng (C)
- Cốt lõi: các mối đe dọa (đọc firmware qua cổng debug, sửa firmware, nghe lén giao tiếp, mật khẩu mặc định dùng chung); khóa đọc flash trên STM32 (RDP level 1 có thể hạ về 0 nhưng sẽ xóa flash; level 2 là vĩnh viễn); secure boot và chuỗi tin cậy; ký và mã hóa bản cập nhật; khóa riêng cho từng thiết bị; secure element; TLS trên MCU (mbedTLS); tiêu chuẩn ETSI EN 303 645 ở mức khái niệm.
- Bài toán: đã bán 5.000 thiết bị dùng chung một mật khẩu Wi-Fi AP và một khóa MQTT. Kế hoạch khắc phục qua OTA.
- Sơ đồ: chuỗi tin cậy khi khởi động.
- Thực hành: bật RDP level 1 trên board thử, quan sát rồi hạ về level 0 (cảnh báo tuyệt đối không thử level 2).
- Liên kết: Security 1-4.

### 6-5 Từ prototype đến sản phẩm (C)
- Cốt lõi: từ board phát triển sang PCB riêng; thiết kế nguồn (LDO và buck, tính tổn hao); bảo vệ (đảo cực, ESD, TVS); EMC/EMI cơ bản và chứng nhận (hợp quy trong nước, CE, FCC ở mức khái niệm); thiết kế cho sản xuất, test sản xuất (jig, nạp hàng loạt, số serial); chọn linh kiện và rủi ro khan hàng; KiCad.
- Bài toán: thiết bị chạy 12 V, cần 3,3 V 200 mA. LDO tiêu tán (12 − 3,3) × 0,2 = 1,74 W và nóng; so với buck hiệu suất khoảng 85%.
- Sơ đồ: các khối nguồn từ đầu vào tới MCU.
- Thực hành: vẽ schematic đơn giản (MCU, LDO, LED, nút) trong KiCad.

## Tầng 7. Dự án thực chiến
Các mục 7-1 đến 7-3 dùng pill `case`, dài 1.800–2.800 từ, 2–3 sơ đồ. Thứ tự: mục tiêu, linh kiện, sơ đồ nối dây, kiến trúc firmware, code các phần chính, kiểm tra và đo, lỗi thường gặp, mở rộng. Khối problem là phần mở rộng để người đọc tự làm.

### 7-1 Dự án: Trạm đo nhiệt độ độ ẩm gửi MQTT (B)
- ESP32 với cảm biến I2C, deep sleep, MQTT qua TLS, OTA, dashboard (Grafana hoặc Node-RED), tính tuổi thọ pin.
- Problem: cảnh báo khi thiết bị mất kết nối quá 30 phút.
- Liên kết: 4-2, 4-5, 3-6.

### 7-2 Dự án: Điều khiển tốc độ động cơ DC (C)
- STM32 PWM cùng mạch cầu H, encoder đo tốc độ bằng timer encoder mode, PID rời rạc (chỉnh Kp, Ki, Kd, chống bão hòa tích phân), đặt tốc độ qua UART, vẽ đồ thị đáp ứng.
- Problem: thêm giới hạn dòng.
- Liên kết: 3-3, 4-1.

### 7-3 Dự án: Mạng CAN hai node (C)
- Hai board F446 (hoặc một F446 và một bộ USB-CAN), transceiver SN65HVD230, điện trở kết cuối, giao thức ứng dụng (bảng ID, chu kỳ), heartbeat, phát hiện mất node, đọc bằng SocketCAN.
- Problem: thêm node thứ ba và một lệnh chẩn đoán đơn giản kiểu UDS.
- Liên kết: 4-3, 6-2.

### 7-4 Lộ trình nghề embedded ở Việt Nam (A)
- Các vị trí (firmware, embedded Linux, automotive, test và HIL); kỹ năng nhà tuyển dụng hay kiểm tra (C, con trỏ, ngắt, giao thức, đọc datasheet); portfolio từ 7-1 đến 7-3 trên GitHub kèm video; câu hỏi phỏng vấn kinh điển (volatile, ISR, endianness, stack và heap, I2C và SPI); kế hoạch 6 tháng cho dev web chuyển sang; nói thẳng về đánh đổi khi chuyển ngành. Không ghi lương cụ thể.
- Bài toán: kế hoạch 6 tháng vừa đi làm vừa học.
- Sơ đồ: các nhánh nghề embedded.
- Dùng pill `core`, độ dài như mục lý thuyết.
