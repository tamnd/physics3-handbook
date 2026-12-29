---
title: Bài tập
source: content/R1-special-relativity/11-electromagnetism-and-relativity/exercises.md
source_hash: "ceed5e11"
translator: agent
reviewed_by: ""
---

## Điện tích cạnh một dòng điện

::: exercise exr:emr-electron-wire {level=1 kind=computation}
Một dây dẫn dài mang dòng \qty{2.0}{A}. Một electron ở cách dây \qty{5.0}{mm} và chuyển động với tốc độ \qty{2.0e6}{m/s}, song song và cùng chiều với dòng điện. (a) Tìm độ lớn và chiều của lực tác dụng lên electron trong hệ của dây. (b) Trong hệ của electron, tìm điện tích trên mỗi đơn vị dài của dây, điện trường của dây tại electron, và lực ở đó. (c) Hai lực khác nhau bao nhiêu?
:::

::: exercise exr:emr-rest-charge {level=2 kind=derivation}
Một điện tích dương $q$ đứng yên cạnh một dây dẫn trung hòa có dòng điện $I$, trong hệ $S$ của dây, nên nó không chịu lực nào. Hãy lấy hệ $S'$ chuyển động với tốc độ $u$ theo chiều dòng điện. (a) Dùng @eq:emr-wire-charge để tìm điện tích trên mỗi đơn vị dài của dây trong $S'$, và lực điện tác dụng lên $q$. (b) Trong $S'$ điện tích chuyển động, và các dòng điện của dây trong $S'$ tạo ra một từ trường. Dùng @eq:emr-transform-b để tìm từ trường ấy, và lực từ tác dụng lên $q$. (c) Chứng tỏ rằng hai lực triệt tiêu nhau.
:::

## Trường của một điện tích chuyển động

::: exercise exr:emr-electron-field {level=1 kind=computation}
Một electron chuyển động với tốc độ $0{,}99c$. Vào lúc nó đi ngang qua, hãy tìm điện trường của nó ở cách nó \qty{1.0}{mm}, thẳng phía trước và ở bên cạnh, rồi so sánh cả hai với điện trường khi đứng yên.
:::

::: exercise exr:emr-pancake-angle {level=2 kind=derivation}
Xét điện trường của một điện tích chuyển động ở khoảng cách cố định $r$, và gọi $\psi$ là góc tính từ mặt phẳng vuông góc với chuyển động. (a) Từ @eq:emr-moving-charge, chứng tỏ rằng điện trường giảm còn một nửa giá trị của nó ở $\psi = 0$ tại nơi $\sin\psi = \sqrt{2^{2/3} - 1}/(\gamma\beta) = 0{,}766/(\gamma\beta)$. (b) Tìm $\psi$ ở tốc độ $0{,}9c$, và so sánh nó với $0{,}766/\gamma$. (c) Tìm $\psi$ với proton của @ex:emr-lhc-field.
:::

::: exercise exr:emr-gauss {level=3 kind=derivation}
Chứng tỏ rằng thông lượng của điện trường @eq:emr-moving-charge qua một mặt cầu bán kính $r$ bao quanh điện tích, vào lúc điện tích ở tâm, bằng $q/\varepsilon_0$ ở mọi tốc độ. (a) Viết thông lượng thành một tích phân theo góc $\theta$, với diện tích $2\pi r^2\sin\theta\,\mathrm{d}\theta$ của một vành trên mặt cầu. (b) Tính tích phân. (c) Giải thích vì sao kết quả phải như vậy.
:::

::: exercise exr:emr-beam-pair {level=2 kind=computation}
Hai electron chuyển động cạnh nhau với tốc độ $0{,}6c$, trên hai đường song song cách nhau \qty{1.0}{mm}. (a) Tìm lực giữa chúng trong hệ của chính chúng. (b) Trong phòng thí nghiệm, tìm lực điện bằng @eq:emr-moving-charge và lực từ bằng @eq:emr-moving-b. (c) Chứng tỏ rằng lực tổng trong phòng thí nghiệm khớp với @eq:emr-force-transverse. Vì sao một chùm electron loe ra chậm hơn khi chuyển động nhanh?
:::

## Các trường trong một hệ khác

::: exercise exr:emr-plane-wing {level=1 kind=computation}
Một máy bay bay ngang với tốc độ \qty{250}{m/s}. Thành phần của từ trường Trái Đất vuông góc với vận tốc và với cánh của máy bay bằng \qty{4.0e-5}{T}. (a) Tìm điện trường dọc theo cánh trong hệ của máy bay. (b) Tìm hiệu điện thế giữa hai đầu cánh, cách nhau \qty{40}{m}. (c) Một vôn kế trên máy bay, với dây đo chạy dọc theo cánh tới hai đầu, không chỉ gì cả. Hãy giải thích vì sao.
:::

::: exercise exr:emr-inverse {level=2 kind=derivation}
Biến đổi các trường $E_y$ và $B_z$ từ $S$ sang $S'$ bằng @eq:emr-transform-e và @eq:emr-transform-b, rồi từ $S'$ trở về $S$ với $-v$ thay cho $v$. Chứng tỏ rằng kết quả lại là $E_y$ và $B_z$.
:::

## Điều mà mọi người quan sát đều đồng ý

::: exercise exr:emr-no-b-frame {level=1 kind=computation}
Trong $S$ có các trường $E_y = \qty{6.0e8}{V/m}$ và $B_z = \qty{1.0}{T}$. (a) Chứng tỏ rằng có một hệ không có từ trường, và tìm vận tốc của hệ ấy. (b) Tìm điện trường trong hệ ấy bằng quy tắc, và kiểm tra nó bằng bất biến $E^2 - c^2B^2$.
:::

::: exercise exr:emr-parallel-frame {level=3 kind=derivation}
Trong $S$, hai trường $\mathbf{E}$ và $\mathbf{B}$ không vuông góc với nhau, và $\mathbf{E} \times \mathbf{B}$ hướng theo $+x$, nên cả hai trường nằm trong mặt phẳng $yz$. (a) Chứng tỏ rằng trong hệ $S'$ chuyển động với tốc độ $v$ theo chiều $+x$, hai trường song song với nhau khi

$$
\frac{v}{1 + v^2/c^2} = \frac{|\mathbf{E} \times \mathbf{B}|}{B^2 + E^2/c^2} .
$$

(b) Kiểm tra kết quả khi $\mathbf{E}$ vuông góc với $\mathbf{B}$ và $E < cB$. (c) Cho $E_y = \qty{2.998e8}{V/m}$, $B_y = \qty{0.50}{T}$ và $B_z = \qty{0.866}{T}$. Tìm $v$, và các trường trong $S'$.
:::

## Bài thực hành

::: exercise exr:emr-lab-run {level=1 kind=computation}
Một lần đo của @lab:emr-coil có mức nghỉ $N_0 = 511{,}5$. Số đọc thấp nhất là 369, và số đọc cao nhất là 654, xuất hiện sau đó \qty{23}{ms}. Trong mô hình của @fig:emr-lab-runs, hai đỉnh xuất hiện khi nam châm ở trước và ở sau điểm giữa của cuộn dây \qty{5.7}{mm}. (a) Tìm $V_\mathrm{p}$. (b) Tìm tốc độ của nam châm. (c) Các số đọc của thùy tụt xuống cộng lại thấp hơn mức nghỉ 3160 bậc. Tìm diện tích của thùy ấy, và so sánh nó với mô hình. (d) Tìm $V_\mathrm{p}\,\Delta t_\mathrm{pp}$, và so sánh nó với độ dốc của đường thẳng trong @fig:emr-lab-runs(b).
:::

::: exercise exr:emr-lab-frames {level=2 kind=derivation}
Một vòng dây bán kính $a$ chuyển động với tốc độ $u$ dọc theo trục $z$ của nó, trong từ trường của một nam châm đứng yên. Ở chỗ dây, từ trường có thành phần $B_\rho$ theo bán kính của vòng dây. (a) Tìm suất điện động quanh vòng dây từ lực từ lên các điện tích của nó. (b) Vòng dây quét qua một dải của một mặt trụ. Không có từ thông tổng nào đi ra khỏi một mặt kín. Dùng điều đó, hãy chứng tỏ rằng từ thông qua vòng dây thay đổi với tốc độ $-2\pi auB_\rho$, để câu (a) khớp với @eq:far-faraday. (c) Tìm lại suất điện động trong hệ của vòng dây, trong đó nam châm chuyển động, bằng @eq:emr-transform-slow.
:::
