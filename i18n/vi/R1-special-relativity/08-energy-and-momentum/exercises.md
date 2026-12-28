---
title: Bài tập
source: content/R1-special-relativity/08-energy-and-momentum/exercises.md
source_hash: "1d86454e"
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

## Các electron của Bertozzi

::: exercise exr:emc-proton-race {level=1 kind=computation}
Một proton có năng lượng nghỉ \qty{938.272}{MeV} nhận động năng \qty{15}{MeV} và bay trên đường bay \qty{8.4}{m} của Bertozzi. Tìm tốc độ của nó theo @eq:emc-beta-k và thời gian bay. So sánh chúng với electron có cùng năng lượng, và với tốc độ của proton theo Newton.
:::

::: exercise exr:emc-weigh-electron {level=2 kind=computation}
Có thể đọc các lần đo của @sec:emc-bertozzi theo chiều ngược lại để cân electron. (a) Từ lần đo ở \qty{0.5}{MeV}, với $t = \qty{3.23e-8}{s}$, tìm $u/c$, rồi $\gamma_u$, rồi $mc^2 = K/(\gamma_u - 1)$. (b) Làm lại với lần đo ở \qty{4.5}{MeV}, với $t = \qty{2.84e-8}{s}$, và thêm hai lần với $t$ ngắn hơn và dài hơn $\qty{0.01e-8}{s}$. (c) Vì sao các lần đo nhanh cân electron kém như vậy?
:::

::: exercise exr:emc-field-track {level=2 kind=computation}
Một electron xuất phát từ trạng thái nghỉ trong điện trường \qty{1}{MV/m} của @ex:emc-push. (a) Nó phải đi bao xa để đạt động năng \qty{15}{MeV} của lần đo nhanh nhất của Bertozzi? (b) Việc đó mất bao lâu? Dùng @eq:emc-constant-force. (c) Tìm tốc độ trung bình của nó trên quãng đường đó.
:::

## Khối lượng hạt nhân

::: exercise exr:emc-dd {level=1 kind=computation}
Hai hạt nhân đơteri có thể tổng hợp theo hai cách: $^2\mathrm{H} + {}^2\mathrm{H} \to {}^3\mathrm{He} + \mathrm{n}$ và $^2\mathrm{H} + {}^2\mathrm{H} \to {}^3\mathrm{H} + {}^1\mathrm{H}$. Các khối lượng nguyên tử là \qty{2.014101778}{u} của hiđrô 2, \qty{3.016029322}{u} của heli 3, \qty{3.016049281}{u} của hiđrô 3 và \qty{1.007825032}{u} của hiđrô 1, còn neutron có \qty{1.008664916}{u} [@wang2021]. Tìm $Q$ của mỗi cách. Heli 3 và neutron chia nhau năng lượng của cách thứ nhất như thế nào?
:::

::: exercise exr:emc-deuteron-split {level=3 kind=derivation}
Một tia gamma có thể tách một hạt nhân đơteri đứng yên thành một proton và một neutron: $\gamma + {}^2\mathrm{H} \to \mathrm{p} + \mathrm{n}$. Dùng các khối lượng của @exr:emc-dd. (a) Tìm năng lượng liên kết $B$ của đơteron theo @eq:emc-binding. (b) Chứng minh rằng tia gamma cần năng lượng ít nhất $E_\gamma = (M_\mathrm{f}^2 - M^2)\,c^2/(2M)$, trong đó $M$ là khối lượng của đơteron và $M_\mathrm{f}$ là tổng khối lượng của proton và neutron. (c) Tính giá trị đó, và chứng minh rằng nó lớn hơn $B$ một lượng $B^2/(2Mc^2)$. Phần năng lượng dư đi đâu?
:::

::: exercise exr:emc-sun-life {level=2 kind=estimation}
Mỗi giây Mặt Trời đốt $\qty{5.98e11}{kg}$ hiđrô (@sec:emc-nuclear). Khoảng 70 phần trăm khối lượng $\qty{1.99e30}{kg}$ của nó lúc đầu là hiđrô, và khoảng một phần mười lượng hiđrô đó nằm trong lõi, đủ nóng để cháy. (a) Với công suất như ngày nay, cả cuộc đời của Mặt Trời dài bao lâu, từ lúc bắt đầu cho tới khi hết hiđrô trong lõi? (b) Đến cuối đời, nó sẽ mất bao nhiêu phần khối lượng của mình?
:::
