---
title: Khí lí tưởng
source: content/T1-thermal-physics/02-the-ideal-gas/index.md
source_hash: "66d1129a"
translator: agent
reviewed_by: ""
---

::: figure fig:gas-opening {fig=t1-02-opening width=1 interactive=gas-tyre}
Một lốp ô tô ở hai nhiệt độ, hình vẽ không theo tỉ lệ. Trong một nhà để xe ở \qty{30}{°C}, đồng hồ đo của lốp chỉ \qty{220}{kPa}. Sau một đêm ở ngoài trời, lốp ở \qty{-5}{°C}, và cùng đồng hồ đo đó chỉ \qty{183}{kPa}. Không có chút không khí nào bị rò ra ngoài. Một đồng hồ đo chỉ phần áp suất vượt quá áp suất của không khí quanh lốp, ở đây là \qty{101.3}{kPa}.
:::

Bạn bơm lốp xe đến \qty{220}{kPa} theo đồng hồ đo, trong nhà để xe ấm ở \qty{30}{°C}. Xe đỗ ngoài trời qua một đêm sương giá. Sáng ra, ở \qty{-5}{°C}, đồng hồ chỉ \qty{183}{kPa} (@fig:gas-opening). Lốp có bị rò không? Không, vì dưới nắng chiều đồng hồ lại chỉ cao lên. Không khí trong lốp vẫn là lượng khí ấy, trong thể tích gần như cũ. Chỉ có nhiệt độ thay đổi, vậy mà số chỉ của đồng hồ đã giảm một phần sáu.

Vì sao áp suất của chất khí lại phụ thuộc vào nhiệt độ? Và vì sao lại giảm đúng chừng ấy? Theo thang Celsius, nhiệt độ đã xuống dưới không, thế mà đồng hồ chỉ giảm một phần sáu. Chương 1 đã cho một nửa câu trả lời. Ở thể tích cố định, áp suất chất khí tỉ lệ với nhiệt độ tính bằng kelvin, mà \qty{268}{K} thấp hơn \qty{303}{K} 12 %. Nên áp suất trong lốp giảm 12 %, từ 321 xuống \qty{284}{kPa}. Đồng hồ chỉ phần áp suất vượt trên áp suất không khí xung quanh. Số chỉ đồng hồ giảm cũng đúng \qty{37}{kPa}, tức một phần sáu của 220.

Chương này cho nửa còn lại: các phân tử khí làm gì. Ta bắt đầu từ các định luật mà Boyle, Charles và Gay-Lussac tìm ra bằng ống thủy ngân và bình không khí. Ta gộp chúng thành một phương trình cho mọi chất khí ở áp suất thấp, định luật khí lí tưởng $pV = nRT$. Sao một định luật lại khớp với mọi chất khí? Để tìm hiểu, ta tính áp suất từ va chạm của phân tử lên thành bình, nhờ động lượng của M1. Rồi ta xem nhiệt độ có nghĩa gì đối với một phân tử. Chương kết thúc với hỗn hợp khí và với giới hạn mà ở đó khí thực thôi là khí lí tưởng. Cuối cùng là bài thực hành, trong đó một xilanh kiểm tra định luật Boyle và đếm phân tử.

Chương này dùng động lượng và động năng của M1, nhiệt độ tuyệt đối của Chương 1, và giá trị trung bình của một dãy số.

## Mục tiêu

Sau chương này bạn có thể:

- dùng các định luật Boyle, Charles và Gay-Lussac, và gộp chúng thành định luật khí lí tưởng $pV = nRT = N k_\mathrm{B} T$;
- dùng lượng chất, hằng số Avogadro và khối lượng mol;
- rút ra áp suất của một chất khí từ động lượng mà các phân tử của nó truyền cho một thành bình;
- hiểu nhiệt độ như số đo động năng trung bình của các phân tử, và tính tốc độ căn quân phương của chúng;
- dùng định luật Dalton về áp suất riêng phần, và nói khi nào một khí thực gần với khí lí tưởng;
- kiểm tra định luật Boyle bằng một xilanh và một cảm biến áp suất, và đếm số phân tử của lượng khí bị nhốt.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu hỏi này trước. Câu nào sai thì đọc lại phần về động lượng trong M1, hoặc @sec:tem-absolute-zero.

::: check chk:gas-ready
1. Một quả bóng \qty{0.06}{kg} đập vào một bức tường với tốc độ \qty{20}{m/s} theo phương pháp tuyến và bật ngược lại với cùng tốc độ đó. Tìm độ biến thiên động lượng của nó.
2. Đổi \qty{-5}{°C} và \qty{30}{°C} ra kelvin.
3. Tìm giá trị trung bình của các số 1, 2 và 3, và giá trị trung bình của các bình phương của chúng. Trung bình của các bình phương có bằng bình phương của trung bình không?
4. Một lực \qty{200}{N} tác dụng lên một diện tích \qty{0.01}{m^2}. Tìm áp suất.
5. Tìm động năng của một khối lượng \qty{2}{kg} chuyển động với tốc độ \qty{3}{m/s}.
:::

## Dự đoán

::: figure fig:gas-predict {fig=t1-02-predict width=0.8}
Áp suất dư của một lốp xe theo nhiệt độ Celsius của không khí trong lốp. Một số đọc: \qty{220}{kPa} ở \qty{30}{°C}. Số đọc ở \qty{-5}{°C} nằm ở đâu?
:::

Trước khi đọc tiếp, hãy nhìn @fig:gas-predict. Lốp xe ở đầu chương chỉ \qty{220}{kPa} trên đồng hồ ở \qty{30}{°C}. Không khí không rò ra và thể tích không đổi. Bạn nghĩ số đọc ở \qty{-5}{°C} sẽ nằm ở đâu? Hãy đánh dấu nó, rồi đánh dấu số đọc ở \qty{0}{°C}. Ở đó đồng hồ có chỉ số không không? Hãy ghi lại câu trả lời, rồi @ex:gas-tyre sẽ tính các số đọc đó.
