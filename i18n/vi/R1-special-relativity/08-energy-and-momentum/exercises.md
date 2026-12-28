---
title: Bài tập
source: content/R1-special-relativity/08-energy-and-momentum/exercises.md
source_hash: "4dc9abe8"
translator: agent
reviewed_by: ""
---

## Động lượng

::: exercise exr:emc-newton-fails {level=1 kind=computation}
Làm lại va chạm của @fig:emc-collision với $u = 0{,}3c$ và $v = 0{,}8c$. (a) Tìm vận tốc và tốc độ của quả bóng $B$ trong $S$ trước va chạm. (b) Tìm độ thay đổi của tổng động lượng Newton theo $y$ trong $S$. (c) Tìm độ thay đổi của $\gamma_u m u_y$ với mỗi quả bóng, và chứng tỏ rằng hai độ thay đổi triệt tiêu nhau.
:::

::: exercise exr:emc-middle {level=2 kind=derivation}
Trong va chạm của @sec:emc-momentum, hệ quy chiếu của Bob chuyển động với tốc độ $v$ dọc trục $x$ của $S$. (a) Tìm tốc độ $v_m$ của hệ quy chiếu trong đó hai quả bóng chuyển động dọc $x$ với tốc độ bằng nhau và ngược chiều. Tính nó với $v = 0{,}6c$ và $v = 0{,}8c$. (b) Chứng tỏ rằng trong hệ quy chiếu này hai quả bóng cũng có vận tốc theo $y$ bằng nhau và ngược chiều, cả trước và sau va chạm. (c) Động lượng Newton được bảo toàn trong hệ quy chiếu này. Vì sao điều đó không biến nó thành một định luật?
:::

::: exercise exr:emc-field {level=2 kind=computation}
Một điện trường \qty{1}{MV/m} đẩy một electron dọc $x$ từ trạng thái đứng yên, như trong @ex:emc-push. (a) Vào lúc nào thì $pc$ bằng năng lượng nghỉ, \qty{0.511}{MeV}? Khi đó tốc độ bằng bao nhiêu? (b) Khi đó động năng bằng bao nhiêu, và electron đã đi được bao xa? Dùng công $F\,x$. (c) Electron của Newton đạt tới $c$ vào đúng thời điểm ở (a). Hãy giải thích vì sao.
:::

## Năng lượng

::: exercise exr:emc-k-electron {level=1 kind=computation}
Tìm động năng của một electron ở $0{,}5c$, $0{,}9c$ và $0{,}99c$, theo MeV, và giá trị của $\tfrac{1}{2}mu^2$ ở mỗi tốc độ.
:::

::: exercise exr:emc-speed-from-k {level=1 kind=computation}
Tìm tốc độ của (a) một proton có động năng \qty{1}{GeV}, và (b) một electron có động năng \qty{25}{keV}, như trong đèn hình của một chiếc ti vi cũ. Trong mỗi trường hợp, hãy so sánh với tốc độ theo Newton.
:::

::: exercise exr:emc-one-percent {level=2 kind=computation}
(a) Dùng @eq:emc-k-series để ước lượng tốc độ mà ở đó $\tfrac{1}{2}mu^2$ của Newton nhỏ hơn động năng 1%. (b) Giải $(\gamma_u - 1)/(\tfrac{1}{2}\beta_u^2) = 1{,}01$ theo $\beta_u$ bằng cách thử dần, rồi so sánh. (c) Cho biết tốc độ ấy theo km/s.
:::

::: exercise exr:emc-kettle {level=1 kind=estimation}
Một ấm điện đun \qty{1.5}{kg} nước từ \qty{20}{°C} lên \qty{100}{°C}. Nhiệt dung riêng của nước là \qty{4186}{J/(kg.K)}. Khối lượng của nước tăng bao nhiêu? Lượng ấy là bao nhiêu phần khối lượng của nó?
:::

::: exercise exr:emc-stick-rest {level=3 kind=derivation}
Một cục khối lượng $m$ chuyển động với tốc độ $0{,}6c$ và va vào một cục giống hệt đang đứng yên. Chúng dính vào nhau. (a) Dùng định luật bảo toàn năng lượng và bảo toàn động lượng để tìm khối lượng $M$ và tốc độ của cục mới. (b) Tìm động năng trước và sau va chạm, theo đơn vị $mc^2$. (c) Chứng tỏ rằng phần động năng bị mất bằng $(M - 2m)c^2$.
:::

## Hệ thức

::: exercise exr:emc-muon {level=1 kind=computation}
Một muon, có năng lượng nghỉ \qty{105.658}{MeV}, có $pc = \qty{200}{MeV}$. Tìm năng lượng, động năng, tốc độ và hệ số Lorentz của nó.
:::

::: exercise exr:emc-lhc-lap {level=2 kind=computation}
Một proton \qty{6.8}{TeV} chạy quanh vòng của Máy va chạm Hadron Lớn, dài \qty{26.659}{km}. (a) Tìm hệ số Lorentz của nó. (b) Một chớp sáng chạy bên cạnh nó. Sau một vòng, chớp sáng vượt lên trước bao xa? (c) Mỗi giây proton chạy được bao nhiêu vòng? Kiểm tra rằng mỗi giây chớp sáng vượt thêm \qty{2.85}{m}.
:::

::: exercise exr:emc-sn1987a {level=3 kind=estimation}
Siêu tân tinh SN 1987A, cách 168 000 năm ánh sáng, đã phát ra một loạt neutrino. Hai máy dò Kamiokande II và IMB đã bắt được 19 hạt trong số đó trong vòng 13 giây, với năng lượng từ 7,5 đến 40 MeV [@hirata1987; @bionta1987]. (a) Một neutrino khối lượng $m$ và năng lượng $E \gg mc^2$ đến muộn hơn ánh sáng một khoảng thời gian $t\,(1 - \beta_u)$, trong đó $t$ là thời gian ánh sáng đi hết quãng đường. Tìm độ trễ với $mc^2 = \qty{1}{eV}$ và $E = \qty{10}{MeV}$. (b) Nếu các neutrino xuất phát cùng một lúc, thì khối lượng bằng bao nhiêu sẽ làm thời điểm đến của các neutrino 10 và 20 MeV trải ra trong 13 giây? (c) Điều này cho biết gì về khối lượng của neutrino?
:::
