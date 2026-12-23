---
title: Bài tập
source: content/B1-physics-of-everyday-things/09-music/exercises.md
source_hash: "4cec767b"
translator: agent
reviewed_by: ""
---

Hãy ghi mỗi đáp án với số chữ số có nghĩa như dữ liệu. Trừ khi bài cho giá trị khác, hãy lấy tốc độ âm thanh trong không khí ở $\qty{20}{°C}$ là $v = \qty{343}{m/s}$. Hãy coi một dây guitar dài $\qty{650}{mm}$ từ lược đàn tới ngựa đàn.

## Âm thanh

::: exercise exr:mus-thunder (Sấm trong một đêm mát) {level=1 kind=computation}
Vào một đêm ở $\qty{10}{°C}$, bạn thấy một tia chớp và nghe tiếng sấm $\qty{4.5}{s}$ sau đó. (a) Hãy dùng @eq:mus-sound-speed để tìm tốc độ âm thanh trong không khí khô. (b) Tia chớp ở cách bao xa? (c) Quy tắc ba giây cho mỗi kilômét lệch khỏi khoảng cách bao nhiêu?
:::

::: exercise exr:mus-sound-data (Tốc độ âm thanh từ dữ liệu) {level=2 kind=data}
Hãy dùng bản trích `speed.csv` của bộ dữ liệu `speed-of-sound-air` [@cramer1993]. (a) Hãy đọc tốc độ trong không khí khô ở $\qty{0}{°C}$ và ở $\qty{30}{°C}$, và tìm tỉ số của chúng. (b) Hãy so sánh tỉ số đó với căn bậc hai của tỉ số các nhiệt độ tuyệt đối. (c) Không khí có độ ẩm tương đối 100 phần trăm nhanh hơn không khí khô ở $\qty{30}{°C}$ bao nhiêu phần trăm? (d) Một cây sáo được lên ở $\qty{440}{Hz}$ trong không khí khô ở $\qty{20}{°C}$. Cùng nốt đó kêu ở tần số nào trong không khí khô ở $\qty{10}{°C}$, đọc từ dữ liệu?
:::

::: exercise exr:mus-hearing (Kích cỡ của âm thanh) {level=1 kind=computation}
(a) Hãy tìm bước sóng trong không khí ở $\qty{20}{°C}$, với $v = \qty{343.36}{m/s}$, của các âm $\qty{20}{Hz}$, $\qty{1.0}{kHz}$ và $\qty{20}{kHz}$. (b) Một cái đầu rộng khoảng $\qty{18}{cm}$. Sóng nào trong ba sóng dài hơn một cái đầu, và sóng nào ngắn hơn?
:::

::: exercise exr:mus-decibel (To và nhỏ) {level=1 kind=computation}
Hãy dùng @eq:mus-decibel. (a) Một âm 94 dB có biên độ áp suất bao nhiêu? (b) Một buổi hòa nhạc rock ở 110 dB và một cuộc nói chuyện ở 60 dB. Biên độ áp suất của chúng khác nhau theo thừa số nào? (c) Biên độ áp suất của một âm 120 dB bằng bao nhiêu phần của $\const{atm}$?
:::

## Dây đàn

::: exercise exr:mus-bass (Dây trầm của một cây guitar bass) {level=1 kind=computation}
Dây thấp nhất của một cây guitar bass được lên ở E1, ở $\qty{41.20}{Hz}$. Chiều dài dao động của nó là $\qty{864}{mm}$, và nó có khối lượng $\qty{20}{g}$ cho mỗi mét. (a) Hãy tìm tốc độ của một sóng trên nó. (b) Hãy tìm lực căng của nó. (c) Vật có khối lượng bao nhiêu treo vào một sợi dây sẽ cho cùng lực căng đó, và lực căng này so với $\qty{70}{N}$ của một dây guitar ra sao?
:::

::: exercise exr:mus-frets (Các phím đàn nằm ở đâu) {level=2 kind=computation}
Mỗi phím của một cây guitar rút ngắn chiều dài dao động đi cùng một tỉ lệ. Chiều dài sau một phím bằng $2^{-1/12} = 0{,}94387$ lần chiều dài trước nó (@fig:mus-exr-frets). (a) Hãy chứng tỏ rằng mười hai phím làm chiều dài giảm một nửa. (b) Phím thứ nhất và phím thứ mười hai cách lược đàn bao xa? (c) Phím thứ nhất và phím thứ hai cách nhau bao xa, và phím thứ mười một và phím thứ mười hai cách nhau bao xa? Vì sao các phím đàn dồn sát nhau về phía ngựa đàn?
:::

::: figure fig:mus-exr-frets {fig=b1-09-exr-frets width=0.85}
Cần của một cây guitar từ lược đàn tới ngựa đàn, với mười hai phím đầu tiên vẽ theo tỉ lệ. Chiều dài dao động là $L$ với dây buông và $L_j$ khi dây được ấn xuống phím $j$. Phím thứ mười hai nằm ở giữa lược đàn và ngựa đàn.
:::

::: exercise exr:mus-violin (Dây A của một cây violin) {level=2 kind=computation}
Dây A của một cây violin được lên ở $\qty{440}{Hz}$. Chiều dài dao động của nó là $\qty{328}{mm}$ và lực căng của nó là $\qty{50}{N}$. (a) Hãy tìm mật độ khối lượng dài của nó. (b) Hãy tìm độ rộng của một dây nylon trơn có khối lượng đó, với khối lượng riêng $\qty{1140}{kg/m^3}$. (c) Người chơi phải ấn dây ở đâu để chơi E5, ở $\qty{659.3}{Hz}$? Hãy cho khoảng cách từ lược đàn.
:::

::: exercise exr:mus-piano (Một dây piano cứng) {level=2 kind=computation}
Một dây piano cho nốt C giữa, ở $\qty{261.6}{Hz}$, là một sợi thép trơn rộng $\qty{1.0}{mm}$ và dài $\qty{0.62}{m}$. Thép có khối lượng riêng $\qty{7850}{kg/m^3}$ và suất Young $\qty{200}{GPa}$. (a) Hãy tìm mật độ khối lượng dài và lực căng của nó. (b) Hãy dùng @eq:mus-stiff để tìm $B$. (c) Mode thứ tám của nó lệch cao hơn $8 f_1$ bao nhiêu phần trăm? Hãy so sánh với bước của một phím đàn, 5,9 phần trăm.
:::

::: exercise exr:mus-pulse-speed (Tốc độ của một xung từ một đường tròn) {level=3 kind=derivation}
Một cái bướu chạy với tốc độ $v$ dọc theo một dây có lực căng $F_\mathrm{T}$ và mật độ khối lượng dài $\mu$. Hãy chạy bên cạnh nó với cùng tốc độ, để cái bướu đứng yên và dây trượt qua nó với tốc độ $v$ (@fig:mus-exr-pulse-frame). Gần đỉnh, cái bướu là một cung tròn bán kính $R$. (a) Một đoạn ngắn của dây ở đỉnh có chiều dài $\Delta s$. Nó cần một lực hướng về tâm bằng bao nhiêu để đi theo cung tròn với tốc độ $v$? (b) Lực căng kéo cả hai đầu của đoạn dây, dọc theo dây. Hãy tìm tổng của các lực kéo này khi cung ngắn. (c) Hãy cho hai lực bằng nhau và tìm $v$. Hãy chứng tỏ rằng đáp án không phụ thuộc vào $R$ cũng không phụ thuộc vào hình dạng của cái bướu.
:::

::: figure fig:mus-exr-pulse-frame {fig=b1-09-exr-pulse-frame width=0.7}
Đỉnh của một cái bướu trên một dây, như một người chạy cùng nó nhìn thấy. Dây trượt qua cái bướu với tốc độ $v$. Một đoạn ngắn có chiều dài $\Delta s$ ở đỉnh đi theo một cung bán kính $R$. Lực căng $F_\mathrm{T}$ kéo mỗi đầu của nó dọc theo dây. Độ dốc của cái bướu được vẽ lớn hơn so với trên một dây thật.
:::

## Ống và chai

::: exercise exr:mus-two-pipes (Một ống hở và một ống kín) {level=1 kind=computation}
Một ống nhựa dài $\qty{0.40}{m}$ và mảnh. Hãy bỏ qua hiệu chỉnh đầu ống. (a) Hãy tìm ba tần số đầu tiên của nó khi nó hở cả hai đầu. (b) Hãy tìm ba tần số đầu tiên của nó khi bạn bịt một đầu bằng lòng bàn tay. (c) Tần số nào của (b) cũng có trong (a)?
:::

::: exercise exr:mus-resonance-tube (Một ống trong nước) {level=2 kind=computation}
Một học sinh giữ một âm thoa $\qty{512}{Hz}$ đang kêu ở trên một ống có bán kính trong $\qty{15}{mm}$, đứng trong một bình cao đựng nước (@fig:mus-exr-resonance-tube). Cô nâng ống lên và thấy âm to nhất khi cột không khí phía trên mặt nước dài $\qty{15.9}{cm}$ và lại to nhất ở $\qty{49.4}{cm}$. (a) Nước đóng kín đầu dưới. Hãy giải thích vì sao hai chiều dài khác nhau nửa bước sóng, và tìm bước sóng và tốc độ âm thanh. (b) Mode thấp nhất có một phần tư bước sóng từ mặt nước tới nút áp suất phía trên miệng ống. Hãy tìm nút đó ở cao hơn miệng ống bao nhiêu, và so sánh với @eq:mus-end-correction. (c) Vì sao cách làm của (a) không cần hiệu chỉnh đầu ống?
:::

::: figure fig:mus-exr-resonance-tube {fig=b1-09-exr-resonance-tube width=0.6}
Một âm thoa ở trên một ống đứng trong một bình nước. Cột không khí từ mặt nước tới miệng ống có chiều dài $\ell$, và có thể nâng ống lên để thay đổi nó. Nút áp suất của mode thấp nhất nằm cao hơn miệng ống một khoảng $e$.
:::

::: exercise exr:mus-organ (Ống đàn organ thấp nhất) {level=2 kind=computation}
Nốt thấp nhất của một cây đàn organ lớn trong nhà thờ là C0, ở $\qty{16.35}{Hz}$. (a) Một ống hở có nốt này trong không khí ở $\qty{20}{°C}$, với $v = \qty{343.36}{m/s}$, dài bao nhiêu? Hãy bỏ qua hiệu chỉnh đầu ống. (b) Người làm đàn organ tiết kiệm chỗ bằng các ống bịt, kín ở đầu trên. Một ống bịt có cùng nốt dài bao nhiêu? (c) Một tai trẻ có nghe được nốt này không? Thay vào đó, người nghe nhận thấy điều gì?
:::

::: exercise exr:mus-bottle-organ (Một cái chai lên ở A3) {level=2 kind=computation}
Một cái chai có thân $\qty{0.50}{L}$ và một cổ thẳng dài $\qty{7.0}{cm}$ với bán kính trong $\qty{9.0}{mm}$. (a) Hãy dùng @eq:mus-helmholtz với chiều dài cái nút $L_\mathrm{n} + 1{,}4r$ để tìm nốt của nó khi chai rỗng. (b) Thể tích không khí nào trong thân chai cho nốt A3, ở $\qty{220}{Hz}$? (c) Bạn phải rót vào bao nhiêu nước? Điều gì xảy ra với nốt nếu bạn rót vào quá nhiều?
:::
