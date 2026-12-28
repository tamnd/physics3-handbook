---
title: Bài tập
source: content/Q1-modern-physics/10-space-quantization/exercises.md
source_hash: "d0eeb397"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hay ba ý. Bài tập mức 3 cần bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Nguyên tử là những nam châm nhỏ

::: exercise exr:stg-coil (Một cuộn dây và một nguyên tử) {level=1 kind=computation}
Một cuộn dây phẳng 100 vòng có bán kính $\qty{1.0}{cm}$ và mang dòng điện $\qty{0.10}{A}$. (a) Tìm mômen từ của nó. (b) Mômen ấy bằng bao nhiêu magneton Bohr?
:::

::: exercise exr:stg-orbit-n (Mômen từ của các quỹ đạo Bohr) {level=2 kind=derivation}
Trên quỹ đạo $n$ của hiđrô, bán kính là $n^2a_0$ và tốc độ là $v_1/n$ (@eq:bhr-radius, @eq:bhr-speed). (a) Dòng điện và diện tích của quỹ đạo thay đổi thế nào theo $n$? (b) Chứng minh rằng mômen từ bằng $n\mu_\mathrm{B}$. (c) Kiểm tra (b) bằng @eq:stg-orbital-moment.
:::

::: exercise exr:stg-earth-larmor (Tuế sai trong từ trường Trái Đất) {level=1 kind=computation}
Một mômen từ quỹ đạo nằm trong từ trường Trái Đất, $\qty{50}{\micro T}$. (a) Tìm tần số Larmor $\omega_\mathrm{L}/(2\pi)$. (b) Một vòng mất bao lâu? (c) Tần số này nằm ở vùng nào của phổ sóng vô tuyến?
:::

## Lực trong từ trường không đều

::: exercise exr:stg-force-edge (Sát lưỡi dao) {level=1 kind=computation}
Ở cách lưỡi dao $\qty{0.150}{mm}$, gradient năm 1922 là $\qty{2.35}{T/mm}$. Tìm lực tác dụng lên một nguyên tử bạc có $\mu_z = \mu_\mathrm{B}$ và gia tốc của nó.
:::

::: exercise exr:stg-bar-magnet (Thanh nam châm là không đủ) {level=2 kind=estimation}
Gần cực của một thanh nam châm mạnh, gradient vào khoảng $\qty{25}{T/m}$. (a) Gradient đó yếu hơn gradient $\qty{1.81}{T/mm}$ ở @ex:stg-splitting-1922 bao nhiêu lần? (b) Với phần còn lại của thiết bị năm 1922, hai chùm sẽ rơi cách nhau bao xa? (c) So sánh khoảng cách ấy với bề rộng của vết khi không có từ trường.
:::

::: exercise exr:stg-classical-middle (Chỗ giữa của dải cổ điển) {level=3 kind=derivation}
Chứng minh rằng dải cổ điển ở @fig:stg-opening a dày nhất ở chính giữa. Các mômen hướng ngẫu nhiên, và động năng trong chùm phân bố theo $K e^{-K/(k_\mathrm{B}T)}$. Bỏ qua bề rộng của khe.
:::

## Thí nghiệm Stern-Gerlach

::: exercise exr:stg-fast-atom (Một nguyên tử nhanh) {level=1 kind=computation}
Một nguyên tử bạc có $\mu_z = \pm\mu_\mathrm{B}$ đi qua nam châm với tốc độ $\qty{900}{m/s}$, ở khoảng cách mà gradient bằng $\qty{1.36}{T/mm}$. Nam châm dài $\qty{3.5}{cm}$. (a) Nó ở trong nam châm bao lâu? (b) Hai chùm của các nguyên tử như vậy rơi cách nhau bao xa?
:::

::: exercise exr:stg-moment-data (Mômen từ ở bốn khoảng cách) {level=2 kind=data}
Bộ dữ liệu `gerlach-stern1922` cho gradient ở các khoảng cách 0,150; 0,201; 0,300 và $\qty{0.400}{mm}$ tính từ lưỡi dao. (a) Với mỗi khoảng cách, tìm mômen từ từ $b = \qty{0.20}{mm}$ như ở @ex:stg-moment-1922, với đỉnh ở $K = 3k_\mathrm{B}T$. (b) Gradient nào cho đúng một magneton Bohr? (c) Gradient ấy nằm giữa hai khoảng cách nào, và theo một đường thẳng nối chúng thì ở đâu?
:::

::: exercise exr:stg-peak (Đỉnh của một dải) {level=3 kind=derivation}
Số nguyên tử trong chùm có động năng từ $K$ đến $K + \mathrm{d}K$ tỉ lệ với $K e^{-K/(k_\mathrm{B}T)}\,\mathrm{d}K$. (a) Chứng minh rằng động năng trung bình là $2k_\mathrm{B}T$. (b) Mỗi nguyên tử rơi tại $z = c/K$ với $c$ là một hằng số. Tìm số nguyên tử trên một đơn vị chiều dài của $z$. (c) Chứng minh rằng số này lớn nhất tại toạ độ $z$ của các nguyên tử có $K = 3k_\mathrm{B}T$.
:::

::: exercise exr:stg-hydrogen (Một chùm hiđrô) {level=2 kind=computation}
Một chùm nguyên tử hiđrô thoát ra từ một lò ở $\qty{300}{K}$. Lấy $K = 2k_\mathrm{B}T$, $\mu = \mu_\mathrm{B}$, gradient $\qty{1000}{T/m}$ và nam châm dài $\qty{3.0}{cm}$. (a) Tìm tốc độ của nguyên tử có động năng này. (b) Tìm độ tách ở cuối nam châm. (c) Vì sao khối lượng của nguyên tử không xuất hiện trong độ tách?
:::

## Spin

::: exercise exr:stg-spots-count (Bao nhiêu chùm?) {level=1 kind=computation}
(a) Các nguyên tử có $l = 3$ và không có mômen từ spin đi qua một gradient. Có bao nhiêu chùm đi ra, và chúng mang những giá trị nào của $\mu_z$? (b) Nguyên tử có $l = 1$ sẽ cho bao nhiêu chùm, và nguyên tử bạc cho bao nhiêu chùm? (c) Vì sao không mômen từ quỹ đạo nào cho được một số chẵn chùm?
:::

## Các bộ lọc nối tiếp

::: exercise exr:stg-two-filters (Bộ lọc đặt nghiêng) {level=1 kind=computation}
Nguyên tử ra khỏi bộ lọc $+z$ và gặp bộ lọc thứ hai có trục hợp với $z$ góc $\theta$. (a) Tỉ lệ đi qua là bao nhiêu khi $\theta = 30^\circ$, và khi $\theta = 150^\circ$? (b) Ở góc nào thì một phần tư số nguyên tử đi qua?
:::

::: exercise exr:stg-filter-chain (Từng bước nhỏ) {level=2 kind=computation}
Nguyên tử ra khỏi bộ lọc $+z$. (a) Chúng qua một bộ lọc ở $60^\circ$ rồi một bộ lọc ở $120^\circ$, cả hai góc đều đo từ $z$. Bao nhiêu phần trong số đó ra khỏi bộ lọc cuối? (b) So sánh với một bộ lọc duy nhất ở $120^\circ$. (c) Thêm bộ lọc thứ tư ở $180^\circ$. Bao nhiêu phần ra khỏi nó, và bao nhiêu phần sẽ qua một bộ lọc duy nhất ở $180^\circ$?
:::

::: exercise exr:stg-many-filters (Quay spin bằng các bộ lọc) {level=3 kind=derivation}
Nguyên tử từ bộ lọc $+z$ đi qua thêm $N$ bộ lọc. Mỗi bộ lọc xoay $180^\circ/N$ so với bộ lọc trước, nên bộ lọc cuối là bộ lọc $-z$. (a) Chứng minh rằng tỉ lệ ra khỏi bộ lọc cuối là $\cos^{2N}(\pi/2N)$. (b) Tính tỉ lệ ấy với $N = 2$, 10 và 100. (c) Chứng minh rằng với $N$ lớn, phần bị mất vào khoảng $\pi^2/(4N)$.
:::

## Hiệu ứng Zeeman

::: exercise exr:stg-cadmium (Vạch đỏ của cadmi) {level=1 kind=computation}
Vạch đỏ của cadmi, $\qty{643.847}{nm}$, cho hiệu ứng Zeeman thường. Trong từ trường $\qty{1.00}{T}$, tìm (a) năng lượng giữa hai mức con kề nhau, (b) khoảng cách giữa các vạch theo tần số và (c) theo bước sóng.
:::

::: exercise exr:stg-zeeman-em (Tỉ số điện tích trên khối lượng từ một vạch) {level=2 kind=data}
Trong từ trường $\qty{0.500}{T}$, vạch đỏ của cadmi, $\qty{643.847}{nm}$, tách thành ba vạch cách nhau $\qty{9.68}{pm}$. (a) Tìm $e/m$ của điện tích phát ra ánh sáng. (b) So sánh với $e/m_\mathrm{e}$ và với tỉ số của ion hiđrô, $\qty{9.6e7}{C/kg}$. (c) Các vạch của chính Zeeman chỉ bị mở rộng chứ chưa tách. Vì sao như vậy vẫn cho đúng bậc độ lớn?
:::

::: exercise exr:stg-sunspot-field (Từ trường yếu nhất mà máy quang phổ thấy được) {level=3 kind=estimation}
Một máy quang phổ Mặt Trời có năng suất phân giải $\lambda/\delta\lambda = 2{,}0 \times 10^5$. Nó quan sát vạch sắt ở $\qty{630.25}{nm}$ có $g_\mathrm{eff} = 2{,}5$, nhìn dọc theo từ trường. (a) Ước lượng từ trường yếu nhất làm vạch tách ra thấy được. (b) Từ trường của Mặt Trời bên ngoài các vết đen vào khoảng $\qty{1e-4}{T}$. Độ tách có cho thấy được từ trường ấy không?
:::

## Bài thực hành

::: exercise exr:stg-lab-distance (Ra xa hơn) {level=1 kind=computation}
Nam châm phía trên trong bài thực hành dịch từ $\qty{30}{mm}$ lên $\qty{45}{mm}$. (a) Từ trường, gradient và lực thay đổi bao nhiêu lần? (b) Kiểm tra đáp số bằng bộ số liệu mô phỏng trong @tbl:stg-magnet-record.
:::

::: exercise exr:stg-lab-moment (Hai mômen từ từ một hàng số liệu) {level=2 kind=data}
Lấy hàng $z = \qty{40}{mm}$ của @tbl:stg-magnet-record, khi hai cực cùng tên đối diện nhau. (a) Tìm mômen từ của nam châm thứ nhất từ từ trường của nó. (b) Tìm gradient và lực, rồi từ đó tìm mômen từ của nam châm thứ hai. (c) Mômen từ ở câu (b) bằng bao nhiêu magneton Bohr?
:::
