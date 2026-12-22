---
title: Có bao nhiêu ánh sáng
source: content/E3-optics/01-what-light-is/06-lit-measuring.md
source_hash: "42aad721"
translator: agent
reviewed_by: ""
---

Hộp của một bóng đèn ghi "800 lm", và cảm biến ánh sáng của một điện thoại ghi "300 lx". Không con số nào là một công suất tính bằng oát. Cả hai đều đến từ phép đo quang, phép đo ánh sáng theo cách mắt nhìn thấy nó. Mục này nối các đơn vị này với độ rọi năng lượng của @sec:lit-em-wave, và đưa ra hai định luật quy định lượng ánh sáng chiếu tới một bề mặt.

## Phép đo bức xạ và phép đo quang

Phép đo bức xạ đo ánh sáng như năng lượng. Các đại lượng của nó là công suất của một nguồn, tính bằng oát, và độ rọi năng lượng của @def:lit-irradiance, tính bằng oát trên mét vuông. Một đầu thu đáp ứng như nhau với mọi bước sóng đo được các đại lượng này.

Mắt không đáp ứng như nhau. Một oát ánh sáng lục trông sáng hơn nhiều so với một oát ánh sáng đỏ, và một oát ánh sáng hồng ngoại hoàn toàn không cho cảm giác nhìn thấy. Phép đo quang gán cho công suất ở mỗi bước sóng một trọng số bằng đáp ứng của một mắt chuẩn. **Hàm hiệu suất sáng** $V(\lambda)$ cho trọng số này (@fig:lit-vlambda). Nó bằng 1 ở \qty{555}{nm}, trong vùng lục, và giảm xuống 0,107 ở \qty{650}{nm} và 0,038 ở \qty{450}{nm}. Hàm này là giá trị trung bình của nhiều người quan sát có thị lực bình thường trong ánh sáng mạnh, do CIE ấn định năm 1924 [@cie2019].

::: figure fig:lit-vlambda {fig=e3-01-vlambda width=0.9}
Hàm hiệu suất sáng $V(\lambda)$ của mắt trong ánh sáng mạnh, từ 360 tới \qty{830}{nm} [@cie2019]. Các điểm đánh dấu bước sóng của một bút laser đỏ (\qty{650}{nm}), ánh sáng vàng của natri (\qty{589}{nm}), một bút laser lục (\qty{532}{nm}) và đỉnh (\qty{555}{nm}). Mỗi nhãn cho hiệu suất phát sáng $K_\mathrm{cd} V(\lambda)$ của ánh sáng chỉ có đúng bước sóng đó.
:::

Các đại lượng của phép đo quang tương ứng với các đại lượng của phép đo bức xạ, với lumen thay cho oát:

- **Quang thông** $\Phi_\mathrm{v}$ của một nguồn, tính bằng lumen (lm), tương ứng với công suất của nó.
- **Độ rọi** $E_\mathrm{v}$ trên một bề mặt, tính bằng lux ($\mathrm{lx} = \mathrm{lm/m^2}$), tương ứng với độ rọi năng lượng.
- **Cường độ sáng** $I_\mathrm{v}$ của một nguồn theo một hướng, tính bằng candela ($\mathrm{cd} = \mathrm{lm/sr}$), là quang thông trên mỗi đơn vị góc khối. Một ngọn nến cho khoảng một candela.

Chỉ số v, viết tắt của visual (thị giác), phân biệt các đại lượng này với các đại lượng của phép đo bức xạ. Candela là một trong bảy đơn vị cơ bản của SI [@bipm2019]. Định nghĩa của nó cố định mối liên hệ giữa hai hệ ở một tần số.

::: definition def:lit-luminous-efficacy (Hiệu suất phát sáng)
**Hiệu suất phát sáng** của ánh sáng là tỉ số giữa quang thông và công suất của nó, tính bằng lumen trên oát. Với ánh sáng có một bước sóng $\lambda$, nó bằng
$$ K = K_\mathrm{cd}\,V(\lambda) , \qquad K_\mathrm{cd} = \qty{683}{lm/W} , $$ {#eq:lit-efficacy}
trong đó $K_\mathrm{cd}$ là hiệu suất phát sáng của ánh sáng có tần số \qty{540}{THz}, do SI cố định. Khi đó độ rọi của ánh sáng có một bước sóng là $E_\mathrm{v} = K_\mathrm{cd} V(\lambda)\, I$.
:::

Tần số \qty{540}{THz} ứng với bước sóng \qty{555.0}{nm} trong không khí, nơi $V = 1$. Với ánh sáng có nhiều bước sóng, quang thông là tổng các công suất ở mỗi bước sóng, mỗi công suất nhân với trọng số $K_\mathrm{cd} V(\lambda)$. Ánh sáng trắng của Mặt Trời có hiệu suất phát sáng khoảng \qty{93}{lm/W}, vì một phần lớn công suất của nó nằm trong vùng hồng ngoại. Ánh sáng của một LED trắng có khoảng \qty{300}{lm/W}. Đừng nhầm các con số này với hiệu suất phát sáng của một bóng đèn, vốn chia số lumen cho công suất điện: một bóng đèn LED tốt cho khoảng \qty{100}{lm} cho mỗi oát điện.

::: example ex:lit-pointer-lux (Một bút laser đỏ và một bút laser lục)
Một bút laser đỏ \qty{650}{nm} và một bút laser lục \qty{532}{nm}, mỗi bút phát \qty{1.0}{mW}. Tìm quang thông của mỗi bút. $V(650) = 0{,}107$ và $V(532) = 0{,}885$ [@cie2019].

*Ước lượng.* Trọng số của ánh sáng lục gấp khoảng tám lần trọng số của ánh sáng đỏ, nên chùm sáng lục trông sáng hơn khoảng tám lần.

*Lời giải.* Theo @eq:lit-efficacy, chùm sáng đỏ có $\Phi_\mathrm{v} = \qty{683}{lm/W} \times 0{,}107 \times \qty{1.0e-3}{W} = \qty{0.073}{lm}$. Chùm sáng lục có $\qty{683}{lm/W} \times 0{,}885 \times \qty{1.0e-3}{W} = \qty{0.60}{lm}$.

*Kiểm tra.* Tỉ số $0{,}60/0{,}073 = 8{,}3$ khớp với ước lượng. Một bút laser lục cùng công suất sáng hơn nhiều đối với mắt, nên ánh chói của nó đi tới xa hơn, chẳng hạn tới người phi công của một máy bay. Các bút laser lục rẻ tiền còn có thể phát ra ánh sáng hồng ngoại mà mắt không thấy. Tập này không dùng bút laser lục.
:::

## Định luật nghịch đảo bình phương và định luật cosin

Một bóng đèn nhỏ phát ánh sáng như nhau theo mọi hướng có cường độ sáng $I_\mathrm{v} = \Phi_\mathrm{v}/(4\pi)$. Ở khoảng cách $r$, quang thông của nó chiếu lên một mặt cầu có diện tích $4\pi r^2$. Trên một bề mặt hướng về phía đèn, độ rọi là $I_\mathrm{v}/r^2$. Nếu bề mặt bị quay đi một góc $\theta$ so với hướng của đèn, nó nhận ánh sáng của một tiết diện nhỏ hơn, và độ rọi giảm theo thừa số $\cos\theta$ (@fig:lit-inverse-square):
$$ E_\mathrm{v} = \frac{I_\mathrm{v}\cos\theta}{r^2} . $$ {#eq:lit-inverse-square}
M2 tìm ra định luật nghịch đảo bình phương cho âm thanh, và A1 dùng nó cho các ngôi sao. Với một đèn không như nhau theo mọi hướng, như một đèn pin, định luật đúng cho từng hướng, với cường độ sáng theo hướng đó. Nó chỉ đúng ở xa đèn, nơi đèn trông như một điểm. Cùng phương trình đó đúng cho độ rọi năng lượng, với cường độ bức xạ tính bằng oát trên steradian.

::: figure fig:lit-inverse-square {fig=e3-01-inverse-square width=1}
(a) Ánh sáng của một đèn nhỏ trong một hình nón có góc khối cố định chiếu lên một diện tích tăng theo $r^2$, nên độ rọi giảm theo $1/r^2$. (b) Một bề mặt bị quay đi góc $\theta$ so với hướng của ánh sáng nhận ánh sáng của tiết diện $A\cos\theta$, nên độ rọi giảm theo thừa số $\cos\theta$.
:::

::: example ex:lit-lamp (Một bóng đèn phía trên mặt bàn)
Một bóng đèn nhỏ \qty{800}{lm} phát ánh sáng như nhau theo mọi hướng. Nó treo cao \qty{2.0}{m} phía trên một mặt bàn. Tìm độ rọi trên mặt bàn ngay dưới đèn, và độ rọi năng lượng ở đó. Ánh sáng của đèn có hiệu suất phát sáng \qty{300}{lm/W}.

*Ước lượng.* Một mặt cầu bán kính \qty{2}{m} có diện tích khoảng \qty{50}{m^2}, nên khoảng $800/50 = 16$ lx tới mặt bàn.

*Lời giải.* Cường độ sáng là $I_\mathrm{v} = \qty{800}{lm}/(4\pi) = \qty{63.7}{cd}$. Ngay dưới đèn $\theta = 0$, nên theo @eq:lit-inverse-square $E_\mathrm{v} = \qty{63.7}{cd}/(\qty{2.0}{m})^2 = \qty{15.9}{lx}$. Độ rọi năng lượng là $I = E_\mathrm{v}/K = \qty{15.9}{lx}/\qty{300}{lm/W} = \qty{0.053}{W/m^2}$.

*Kiểm tra.* Đơn vị $\mathrm{cd/m^2}$ là $\mathrm{lm\,sr^{-1}\,m^{-2}}$, và steradian là một tỉ số, nên nó là $\mathrm{lm/m^2}$, tức lux. Độ rọi này thấp đối với việc đọc sách, vốn cần khoảng 300 lx: một đèn đọc sách ở gần trang sách hơn nhiều. Độ rọi năng lượng bằng $4 \times 10^{-5}$ của ánh sáng Mặt Trời, và trường của nó là $E_0 = \qty{6.3}{V/m}$ theo @eq:lit-irradiance.
:::

Một số độ rọi điển hình: ánh sáng Mặt Trời trực tiếp khoảng \qty{100000}{lx}, một ngày nhiều mây vài nghìn lux, một văn phòng khoảng \qty{500}{lx}, một căn phòng ban đêm khoảng \qty{100}{lx}, một đường phố ban đêm khoảng \qty{10}{lx}, và trăng tròn khoảng \qty{0.2}{lx}. Mắt làm việc được với tất cả các giá trị này, một khoảng rộng tới $10^{6}$ lần, và nó không nhận ra khoảng này lớn đến mức nào.

## Cảm biến ánh sáng của điện thoại

Phần lớn điện thoại có một cảm biến ánh sáng gần camera trước, dùng để đặt độ sáng của màn hình. Nó là một điốt quang nhỏ có một kính lọc cho nó một đáp ứng gần với $V(\lambda)$, và điện thoại báo số đọc của nó bằng lux. Ứng dụng phyphox hiển thị số đọc này [@staacks2018]. Cảm biến là một đầu thu bậc hai: dòng điện của nó tỉ lệ với độ rọi, lấy trung bình qua vài chục mili giây.

Một cảm biến đặt sau một cửa sổ phẳng sẽ tuân theo định luật cosin của @eq:lit-inverse-square. Một cảm biến thực có một cửa sổ nhỏ và một tấm khuếch tán, và đáp ứng của nó giảm nhanh hơn $\cos\theta$ ở các góc lớn. Hiệu chuẩn của nó chính xác trong khoảng 10 đến 20 phần trăm. Với bài thực hành của @sec:lit-torch-lab, điều này không quan trọng lắm, vì bài thực hành dùng tỉ số giữa các số đọc của cùng một cảm biến.

::: check chk:lit-measuring
1. Cảm biến ánh sáng của điện thoại đo đại lượng nào trong các đại lượng công suất, quang thông, độ rọi năng lượng và độ rọi? Cho biết đơn vị của nó.
2. Tìm hiệu suất phát sáng của ánh sáng \qty{600}{nm}, nơi $V = 0{,}631$.
3. Một bóng đèn \qty{20}{cd} treo cao \qty{1.5}{m} phía trên một mặt bàn. Tìm độ rọi trên mặt bàn ngay dưới đèn, và tại chỗ ánh sáng tới theo góc \qty{30}{°} so với phương thẳng đứng, nếu đèn như nhau theo mọi hướng.
4. Vì sao \qty{1}{W} ánh sáng đỏ và \qty{1}{W} ánh sáng lục cho các số đọc khác nhau tính bằng lux?
:::
