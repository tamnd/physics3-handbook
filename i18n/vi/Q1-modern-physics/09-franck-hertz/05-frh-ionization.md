---
title: Năng lượng ion hoá và sự hấp thụ
source: content/Q1-modern-physics/09-franck-hertz/05-frh-ionization.md
source_hash: "fcc6dfed"
translator: agent
reviewed_by: ""
---

Franck và Hertz từng coi $\qty{4.9}{V}$ của họ là năng lượng ion hoá thuỷ ngân. Năng lượng ấy, tức công cần để giải phóng electron ngoài cùng, nay đã biết cho gần như mọi nguyên tố. Đặt cạnh nhau, các giá trị cho thấy nguyên tử nào giữ chặt electron và nguyên tử nào dễ nhả một electron.

## Năng lượng ion hoá của các nguyên tố

Chương 8 đã định nghĩa năng lượng ion hoá của nguyên tử (@sec:bhr-bohr-model). Ở đây $E_\mathrm{i}$ chỉ năng lượng ion hoá thứ nhất, tức năng lượng giải phóng một electron khỏi nguyên tử trung hoà ở trạng thái cơ bản. NIST liệt kê $E_\mathrm{i}$ của các nguyên tố từ hiđrô tới hassi, $Z = 108$ [@kramida2026]. Phần lớn các giá trị là số đo, nhiều giá trị chính xác tới sáu chữ số hoặc hơn, và một số ít là giá trị tính toán, @fig:frh-ionization.

::: figure fig:frh-ionization {fig=q1-09-ionization width=1}
Năng lượng ion hoá thứ nhất $E_\mathrm{i}$ của các nguyên tố theo số hiệu nguyên tử $Z$, theo Cơ sở dữ liệu Phổ nguyên tử của NIST [@kramida2026]. Các khí hiếm (phía trên) nằm ở các đỉnh, còn các kim loại kiềm (phía dưới) nằm ở các đáy. Vòng tròn rỗng là các giá trị tính toán hay ước lượng chứ không phải đo được.
:::

Đồ thị có hình răng cưa. Mỗi răng bắt đầu thấp ở một kim loại kiềm, leo lên không đều và kết thúc cao ở một khí hiếm. Heli có giá trị lớn nhất, $\qty{24.587}{eV}$. Nguyên tố kế tiếp, liti, chỉ cần $\qty{5.392}{eV}$. Neon có $\qty{21.565}{eV}$ còn natri có $\qty{5.139}{eV}$, argon có $\qty{15.760}{eV}$ còn kali có $\qty{4.341}{eV}$. Xesi có giá trị nhỏ nhất, $\qty{3.894}{eV}$; franxi, ở hàng dưới, cao hơn một chút với $\qty{4.073}{eV}$. Các đỉnh khí hiếm thấp dần xuống dưới bảng, từ heli tới radon với $\qty{10.749}{eV}$. Thuỷ ngân, với $\qty{10.438}{eV}$, tạo một đỉnh nhỏ hơn của riêng nó, ở cuối một dãy kim loại chuyển tiếp.

Hình răng cưa cho thấy electron nằm trong các lớp, như các lớp K, L và M ở Chương 5 (@sec:xry-xrays). Khí hiếm có lớp ngoài cùng đầy, và mỗi electron trong lớp ấy cảm nhận phần lớn điện tích của hạt nhân. Nguyên tử kim loại kiềm kế tiếp có một electron đứng riêng trong một lớp mới, xa hơn. Các lớp đầy bên dưới che chắn phần lớn điện tích hạt nhân khỏi nó, nên nó bị giữ lỏng lẻo. Dọc một hàng, điện tích hạt nhân tăng thêm một sau mỗi bước, còn lớp electron không lớn thêm bao nhiêu, nên $E_\mathrm{i}$ tăng dần. Đà tăng có vài chỗ trũng nhỏ, chẳng hạn từ beri, $\qty{9.323}{eV}$, sang bo, $\qty{8.298}{eV}$, và từ nitơ, $\qty{14.534}{eV}$, sang oxi, $\qty{13.618}{eV}$. Tập Q2 giải thích chúng bằng các phân lớp và spin của electron.

::: example ex:frh-sodium-ie (Năng lượng ion hoá của natri)
Natri có 11 electron, 10 trong số đó ở các lớp đầy. Hãy đoán năng lượng ion hoá của nó từ mẫu Bohr, với electron ngoài cùng ở lớp $n = 3$ và các lớp đầy che chắn 10 điện tích. So sánh với giá trị NIST $\qty{5.13908}{eV}$, rồi tìm điện tích hiệu dụng và $n^*$ khớp với giá trị ấy.

Khi được che chắn hoàn toàn, electron ngoài cùng thấy điện tích $e$, như trong hiđrô. Mẫu Bohr khi đó cho $\qty{13.606}{eV}/3^2 = \qty{1.512}{eV}$, chỉ bằng 29 phần trăm giá trị đo. Thay vào đó, hãy viết năng lượng là $E_\mathrm{i} = \qty{13.606}{eV} \times Z_\mathrm{eff}^2/n^2$ với $n = 3$. Điều này cho $Z_\mathrm{eff} = 3\sqrt{5{,}13908/13{,}6057} = 1{,}844$: sự che chắn còn xa mới hoàn toàn. Với hằng số Rydberg của natri, $R_\mathrm{Na}hc = \qty{13.6054}{eV}$, và $Z_\mathrm{eff} = 1$, cùng giá trị ấy cho $n^* = \sqrt{13{,}6054/5{,}13908} = 1{,}627$ và độ hụt lượng tử $3 - 1{,}627 = 1{,}373$. Đây chính là độ hụt của mức cơ bản 3s trong @tbl:bhr-sodium-defects.
:::

Electron ngoài cùng của natri không ở yên bên ngoài lõi. Như Q2 sẽ cho thấy, electron 3s dành một phần thời gian ở bên trong các lớp đầy, nơi nó cảm nhận nhiều điện tích hạt nhân hơn. Điều này giữ nó chặt hơn mức che chắn hoàn toàn cho phép. Ví dụ trên diễn tả cùng một sự thật ấy theo hai cách: một điện tích hiệu dụng lớn hơn 1, hoặc một số hiệu dụng $n^*$ nhỏ hơn 3.

## Kích thích bằng ánh sáng và bằng electron

Khí lạnh cũng nhận năng lượng từ ánh sáng. Chương 8 đã chỉ ra ánh sáng nào: chất khí hấp thụ những vạch xuất phát từ mức mà nguyên tử của nó đang ở (@sec:bhr-sun-and-flames). Ánh sáng và electron kích thích cùng những mức ấy, nhưng theo những quy tắc khác nhau. Photon bị hấp thụ trọn vẹn, nên năng lượng của nó phải khớp với bậc từ trạng thái cơ bản lên một mức, trong phạm vi độ rộng của vạch. Có những bậc mà một photon hoàn toàn không được phép đi. Electron thì không cần khớp. Nó trao cho nguyên tử đúng một bậc và giữ phần còn lại, nên mọi electron vượt ngưỡng của một mức đều kích thích được mức ấy.

Vì thế va chạm đạt tới những mức mà ánh sáng không đạt tới. Không ánh sáng nào từ trạng thái cơ bản đưa được nguyên tử thuỷ ngân lên mức $6^3P_0$, hay nguyên tử neon lên hai mức 3s có $J = 0$ và $J = 2$. Electron vẫn kích thích được tất cả các mức đó, và ống của Rapior đã đọc ra mức $6^3P_0$ từ các khoảng cách của nó (@sec:frh-meaning). Về phần mình, ánh sáng là công cụ dò sắc nét hơn. Các mức của NIST suy ra từ bước sóng của các vạch, đo chính xác tới một phần $10^7$ hoặc hơn. Một đường cong Franck-Hertz chỉ xác định một mức chính xác tới khoảng một phần trăm. Trên $E_\mathrm{i}$, cả hai quy tắc đều thay đổi. Photon hay electron có năng lượng lớn hơn $E_\mathrm{i}$ có thể giải phóng một electron, và electron này mang đi phần năng lượng còn lại, như ở Chương 4.

::: check chk:frh-ionization
1. Việc nào cần nhiều năng lượng hơn: kích thích nguyên tử neon lên mức 3p cao nhất, hay ion hoá nguyên tử natri? Gấp bao nhiêu lần?
2. Liti có $E_\mathrm{i} = \qty{5.392}{eV}$, với electron ngoài cùng ở lớp $n = 2$. Tìm $Z_\mathrm{eff}$.
3. Một photon $\qty{4.80}{eV}$ có kích thích được nguyên tử thuỷ ngân từ trạng thái cơ bản không? Còn một electron $\qty{4.80}{eV}$ thì sao?
:::
