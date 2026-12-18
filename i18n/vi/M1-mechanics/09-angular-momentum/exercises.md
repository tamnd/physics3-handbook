---
title: Bài tập
source: content/M1-mechanics/09-angular-momentum/exercises.md
source_hash: "1d98489b"
translator: agent:m1ch09
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Coi các vật nhỏ là chất điểm, trừ khi đề bài nói khác.

## Mômen động lượng của một chất điểm

::: exercise exr:l-two-points (Một quả bóng, hai điểm) {level=1 kind=computation}
Một quả bóng $\qty{0.50}{kg}$ chuyển động trong mặt phẳng $xy$. Tại một thời điểm, nó ở $(3{,}0;\ 4{,}0)\ \mathrm{m}$ với vận tốc $(-2{,}0;\ 1{,}0)\ \mathrm{m/s}$, như @fig:exr-l-two-points cho thấy. (a) Tìm mômen động lượng của quả bóng đối với gốc $O$. (b) Tìm mômen động lượng của nó đối với điểm $A = (1{,}0;\ 1{,}0)\ \mathrm{m}$. (c) Đối với những điểm nào của mặt phẳng thì mômen động lượng của quả bóng bằng không?
:::

::: figure fig:exr-l-two-points {fig=m1-09-exr-l-two-points width=0.5}
Một quả bóng ở $(3{,}0;\ 4{,}0)\ \mathrm{m}$ với vận tốc $\mathbf{v}$, gốc $O$ và điểm $A$. Đường nét đứt là đường chuyển động (@exr:l-two-points).
:::

::: exercise exr:puck-hole (Vật trượt buộc vào sợi dây) {level=2 kind=computation}
Một vật trượt $\qty{0.20}{kg}$ trượt trên một mặt bàn nhẵn theo đường tròn bán kính $\qty{0.40}{m}$ với tốc độ $\qty{2.0}{m/s}$. Sợi dây buộc vào nó đi xuống qua một lỗ nhỏ ở tâm đường tròn, như @fig:exr-puck-hole cho thấy. Bạn kéo dây từ từ ở phía dưới cho đến khi bán kính còn $\qty{0.10}{m}$. (a) Vì sao mômen động lượng của vật trượt đối với lỗ không đổi? (b) Tìm tốc độ cuối, và động năng trước và sau. (c) Ở mỗi bán kính, lực căng là $T = mv^2/r$. Chứng minh rằng công của lực căng, $\int T\,\mathrm{d}r$ từ $\qty{0.10}{m}$ đến $\qty{0.40}{m}$, bằng độ biến thiên của động năng. (d) Lực căng lúc cuối bằng bao nhiêu?
:::

::: figure fig:exr-puck-hole {fig=m1-09-exr-puck-hole width=0.6}
Một vật trượt trên mặt bàn nhẵn, buộc vào sợi dây đi qua một lỗ ở tâm đường tròn của nó. Một bàn tay kéo dây từ từ ở phía dưới (@exr:puck-hole).
:::

::: exercise exr:hurricane-l (Mômen động lượng của một cơn bão) {level=1 kind=estimation}
Mô hình hóa một cơn bão như một đĩa không khí bán kính $\qty{250}{km}$, cao $\qty{10}{km}$, khối lượng riêng khoảng $\qty{1}{kg/m^3}$, quay như một vật rắn với tốc độ $\qty{25}{m/s}$ ở mép. (a) Ước tính khối lượng và mômen động lượng của nó đối với trục của nó. (b) Không khí đã lấy mômen động lượng này từ phần rắn của Trái Đất. Bỏ qua độ nghiêng của trục cơn bão, và dùng mômen động lượng của chuyển động tự quay của Trái Đất trong @ex:earth-spin-l. Độ dài của ngày thay đổi bao nhiêu? Bạn có đo được sự thay đổi đó không?
:::

## Bảo toàn mômen động lượng

::: exercise exr:disc-drop (Đất sét trên bàn xoay của thợ gốm) {level=1 kind=computation}
Bàn xoay của một thợ gốm là một đĩa đồng chất $\qty{8.0}{kg}$, bán kính $\qty{0.25}{m}$. Nó quay tự do với tốc độ $60\ \text{vòng/phút}$. Một cục đất sét $\qty{2.0}{kg}$ rơi thẳng xuống đĩa và dính vào đĩa ở cách trục $\qty{0.10}{m}$, như @fig:exr-disc-drop cho thấy. (a) Tìm tốc độ quay mới của bàn xoay theo vòng/phút. (b) Bao nhiêu phần động năng bị mất?
:::

::: figure fig:exr-disc-drop {fig=m1-09-exr-disc-drop width=0.5}
Một cục đất sét rơi xuống bàn xoay đang quay của thợ gốm, cách trục $\qty{0.10}{m}$ (@exr:disc-drop).
:::

::: exercise exr:merry-go-round-child (Em nhỏ nhảy lên đu quay) {level=2 kind=computation}
Một đu quay ở sân chơi là một đĩa đồng chất $\qty{150}{kg}$, bán kính $R = \qty{2.0}{m}$, đặt trên một ổ trục không ma sát. Đu quay đang đứng yên. Một em nhỏ $\qty{30}{kg}$ chạy với tốc độ $\qty{4.0}{m/s}$ dọc theo một đường tiếp xúc với mép đĩa và nhảy lên ở mép, như @fig:exr-merry-go-round cho thấy. (a) Tìm vận tốc góc của đu quay và em nhỏ. (b) Bao nhiêu động năng bị mất? (c) Sau đó em nhỏ đi vào đến chỗ cách trục $\qty{0.50}{m}$. Tìm vận tốc góc mới và công mà em nhỏ thực hiện.
:::

::: figure fig:exr-merry-go-round {fig=m1-09-exr-merry-go-round width=0.5}
Một đu quay đứng yên, nhìn từ trên xuống. Một em nhỏ chạy với tốc độ $\qty{4.0}{m/s}$ dọc theo một đường tiếp xúc với mép đĩa (@exr:merry-go-round-child).
:::

::: exercise exr:rod-hit-end (Vật trượt va vào thanh trên mặt băng) {level=2 kind=computation}
Một thanh đồng chất $\qty{1.0}{kg}$, dài $\qty{1.0}{m}$, nằm yên trên mặt băng nhẵn. Một vật trượt $\qty{0.10}{kg}$ trượt với tốc độ $\qty{5.0}{m/s}$ theo phương vuông góc với thanh, va vào một đầu thanh và dính vào đó, như @fig:exr-rod-hit-end cho thấy. (a) Tìm vận tốc của khối tâm của thanh và vật trượt sau va chạm. (b) Tìm vận tốc góc sau va chạm. Dùng mômen động lượng đối với khối tâm của thanh và vật trượt. (c) Bao nhiêu phần động năng bị mất?
:::

::: figure fig:exr-rod-hit-end {fig=m1-09-exr-rod-hit-end width=0.6}
Một thanh nằm yên trên mặt băng nhẵn, nhìn từ trên xuống, và một vật trượt đang trượt về phía một đầu thanh (@exr:rod-hit-end).
:::

::: exercise exr:helicopter-tail (Vì sao trực thăng có cánh quạt đuôi) {level=1 kind=context}
Động cơ của một trực thăng cung cấp $\qty{600}{kW}$ cho cánh quạt chính, cánh quạt này quay với $\qty{30}{rad/s}$ khi bay ổn định. Cánh quạt đuôi cách trục của cánh quạt chính $\qty{7.5}{m}$, như @fig:exr-helicopter-tail cho thấy. (a) Động cơ tác dụng lên cánh quạt chính một mômen lực bằng bao nhiêu? (b) Nếu không có cánh quạt đuôi, thân trực thăng sẽ chuyển động thế nào? (c) Cánh quạt đuôi phải tạo ra một lực ngang bằng bao nhiêu?
:::

::: figure fig:exr-helicopter-tail {fig=m1-09-exr-helicopter-tail width=0.5}
Một trực thăng nhìn từ trên xuống. Cánh quạt chính quay ngược chiều kim đồng hồ, và cánh quạt đuôi, cách trục $\qty{7.5}{m}$, đẩy sang ngang với lực $\mathbf{F}$ (@exr:helicopter-tail).
:::

::: exercise exr:cm-torque-derivation (Định lí cho chuyển động tự quay) {level=3 kind=derivation}
Chứng minh @eq:torque-l-cm: tốc độ biến thiên của mômen động lượng riêng $\mathbf{L}_{\text{cm}}$ bằng tổng mômen ngoại lực đối với khối tâm, kể cả khi khối tâm chuyển động có gia tốc. Bắt đầu từ @eq:l-orbital-spin và @eq:torque-angular-momentum-system đối với một điểm cố định $O$. Dùng $M\dot{\mathbf{v}}_\mathrm{cm} = \mathbf{F}^{\text{ext}}$ trong @der:cm-motion.
:::

## Bài thực hành

::: exercise exr:chair-lab-result (Dùng chiếc ghế của bạn) {level=2 kind=data}
Dùng các giá trị $I_0$ và $I_\mathrm{a}$ của bạn trong @lab:swivel-chair, hoặc các giá trị mẫu $I_0 = \qty{2.30}{kg m^2}$ và $I_\mathrm{a} = \qty{1.64}{kg m^2}$. (a) Dự đoán tỉ số $k = \omega_2/\omega_1$ với hai chai $\qty{1.0}{kg}$, giữ ở $r_{\text{out}} = \qty{0.70}{m}$ và $r_{\text{in}} = \qty{0.20}{m}$. (b) Trong lần đo C1 của bản ghi mẫu, với các chai $\qty{0.50}{kg}$, $\omega_1 = \qty{1.792}{rad/s}$ và $\omega_2 = \qty{3.457}{rad/s}$. Tìm động năng trước và sau khi thu tay. (c) Hai tay bạn đã thực hiện một công bằng bao nhiêu? Năng lượng đó đến từ đâu?
:::

::: exercise exr:spinup-program (Ma sát trong lúc thu tay) {level=2 kind=computation}
Một chiếc ghế và người ngồi trên đó có $I_{\text{out}} = \qty{5.65}{kg m^2}$ khi dang tay và $I_{\text{in}} = \qty{2.40}{kg m^2}$ khi thu tay. Ổ trục gây ra một mômen lực ma sát không đổi $\tau_f = \qty{0.25}{N m}$ ngược chiều quay. Lúc $t = 0$, ghế quay với $\qty{2.05}{rad/s}$ khi người dang tay. Lúc $t = \qty{4.0}{s}$, người bắt đầu thu tay, và $I$ giảm tuyến tính đến $I_{\text{in}}$ trong thời gian $T$. (a) Viết một chương trình ngắn tính từng bước $\mathrm{d}L/\mathrm{d}t = -\tau_f$ với $\omega = L/I(t)$, và tìm $k = \omega(4{,}0\ \mathrm{s} + T)/\omega(4{,}0\ \mathrm{s})$ với $T = 0{,}2$, $0{,}4$, $1{,}0$ và $\qty{2.0}{s}$. (b) Chứng minh rằng $k = (I_{\text{out}}/I_{\text{in}})(1 - \tau_f T/L_4)$, trong đó $L_4$ là mômen động lượng lúc $t = \qty{4.0}{s}$, với mọi dạng của $I(t)$, và so sánh với chương trình của bạn. (c) Các lần thu tay trong bài thực hành kéo dài khoảng $\qty{0.4}{s}$. Ma sát làm tỉ số giảm bao nhiêu phần trăm?
:::
