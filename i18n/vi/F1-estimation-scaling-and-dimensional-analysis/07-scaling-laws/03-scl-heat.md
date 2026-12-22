---
title: Bề mặt, thể tích và nhiệt
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/03-scl-heat.md
source_hash: "ee9a68b3"
translator: agent:f1
reviewed_by: ""
---

Một động vật máu nóng tạo ra nhiệt trong toàn bộ thể tích của nó và mất nhiệt qua da của nó. Định luật bình phương-lập phương quyết định hai đại lượng này thay đổi theo kích thước của nó như thế nào. Cùng định luật đó quyết định một vật cần bao lâu để nóng lên hay nguội đi.

## Nhiệt tạo ra và nhiệt mất đi

Lấy một động vật giữ cơ thể của nó ở một nhiệt độ cao hơn không khí $\Delta T$. Giả sử mỗi kilôgam của cơ thể nó tạo ra cùng một công suất nhiệt $p$. Nó tạo ra công suất $pM \propto L^{3}$ và mất một công suất tỉ lệ với $A\,\Delta T \propto L^{2}\,\Delta T$, qua một lớp da và một lớp lông cùng loại. Ở trạng thái dừng hai công suất bằng nhau, nên
$$ \Delta T \propto \frac{pM}{A} \propto L . $$ {#eq:scl-heat-balance}
Một động vật lớn có cùng $p$ thì ấm hơn, và một động vật nhỏ thì lạnh hơn. Để giữ cùng $\Delta T$, mỗi kilôgam của một động vật nhỏ phải tạo ra nhiều nhiệt hơn, với
$$ p \propto \frac{A}{M} \propto \frac{1}{L} \propto M^{-1/3} . $$ {#eq:scl-heat-per-kg}
Định luật đúng cho các động vật có một hình dạng, với cùng da và lông, trong cùng không khí. @fig:scl-heat cho hai công suất theo kích thước trên các trục logarit.

::: figure fig:scl-heat {fig=f1-07-heat width=1}
Nhiệt tạo ra trong thể tích và nhiệt mất đi qua bề mặt, cho các vật có một hình dạng ở một nhiệt độ, trên các trục logarit. Hai đường thẳng có độ dốc 3 và 2 và cắt nhau tại một kích thước.
:::

::: example ex:scl-mouse (Một con chuột nhắt và một người)
Một con chuột nhắt có khối lượng 20 g và một người có khối lượng 70 kg. Nếu hai bên có cùng hình dạng và cùng lớp lông, con chuột cần nhiều nhiệt hơn cho mỗi kilôgam bao nhiêu lần?

*Kích thước.* $L_\text{person}/L_\text{mouse} = (70/0.020)^{1/3} = 3500^{1/3} = 15.2$.

*Nhiệt.* Theo @eq:scl-heat-per-kg, con chuột cần nhiều nhiệt hơn cho mỗi kilôgam 15,2 lần.

*Ý nghĩa.* Một con chuột nhắt ăn nhiều hơn một người rất nhiều so với khối lượng của nó. Các động vật thật không giữ một hình dạng và một lớp lông, và Chương 8 cho thấy tốc độ tạo nhiệt đo được cho mỗi kilôgam theo một số mũ khác.
:::

## Thời gian để nguội

Một vật cần bao lâu để đạt nhiệt độ của môi trường xung quanh? Hai trường hợp cho hai định luật.

*Bề mặt quyết định thời gian.* Khi nhiệt truyền dễ dàng bên trong vật, vật có một nhiệt độ tại mỗi thời điểm, và bề mặt giữ nhiệt lại. Nhiệt cần lấy đi tỉ lệ với $V$, và công suất đi ra tỉ lệ với $A$. Vậy thời gian tăng theo $V/A \propto L$. Đây là trường hợp của một vật nhỏ bằng kim loại trong không khí đứng yên.

*Bên trong quyết định thời gian.* Khi bề mặt được giữ ở nhiệt độ của môi trường xung quanh, như trong nước sôi, nhiệt phải truyền từ tâm ra bề mặt bằng dẫn nhiệt. Khi đó các đại lượng duy nhất là kích thước $L$ và độ khuếch tán nhiệt $\kappa$ của vật liệu, tính bằng $\mathrm{m^{2}/s}$. Nó là độ dẫn nhiệt chia cho nhiệt dung của mỗi đơn vị thể tích. Thời gian duy nhất mà chúng cho là $L^{2}/\kappa$, nên thời gian để đạt một trạng thái cho trước là
$$ t_\text{cool} = \beta\,\frac{L^{2}}{\kappa} , $$ {#eq:scl-cooling}
với $\beta$ là một số phụ thuộc vào hình dạng và vào trạng thái. Định luật này cần bề mặt ở nhiệt độ bên ngoài, nên một vật lớn gấp đôi cần thời gian gấp 4 lần (@fig:scl-cooling). Tập T1 Vật lí nhiệt xét sự truyền nhiệt bằng dẫn nhiệt, và Chương 6 của tập B1 cho số Biot, tỉ số quyết định trường hợp nào trong hai trường hợp áp dụng.

::: figure fig:scl-cooling {fig=f1-07-cooling width=1 interactive=scl-cooling}
Nhiệt độ tại tâm của hai quả cầu cùng một vật liệu, bán kính $R$ và $2R$, sau khi bề mặt của chúng được đặt ở một nhiệt độ cao hơn, theo thời gian. Các chấm đánh dấu 90 % của sự thay đổi.
:::

::: example ex:scl-potato (Một củ khoai tây lớn gấp đôi)
Một củ khoai tây tròn bán kính 2,5 cm được cho vào nước sôi. Lấy $\kappa = \qty{1.4e-7}{m^2/s}$, gần với giá trị của nước. Với một quả cầu có bề mặt được giữ ở nhiệt độ của nước, tâm đạt 90 % của sự thay đổi khi $\kappa t_\text{cool}/R^{2} = 0.304$. Tìm thời gian cho củ khoai tây này và cho một củ khoai tây có bán kính gấp đôi.

*Củ khoai tây nhỏ.* $t_\text{cool} = 0.304 \times (\qty{0.025}{m})^{2}/(\qty{1.4e-7}{m^2/s}) = \qty{1.36e3}{s}$, tức 22,6 phút.

*Củ khoai tây lớn.* Theo @eq:scl-cooling, thời gian dài hơn $2^{2} = 4$ lần: 90,3 phút.

*Ý nghĩa.* Hãy cắt một củ khoai tây lớn thành các miếng trước khi luộc. Các miếng có kích thước bằng một nửa chín trong một phần tư thời gian. Trong lò nướng, không khí truyền nhiệt cho bề mặt chậm, bề mặt không đạt ngay nhiệt độ của lò, và thời gian tăng ít hơn 4 lần.
:::

::: check chk:scl-heat
1. Một con chuột chù và một con chuột nhắt có một hình dạng và có khối lượng 5 g và 20 g. Theo @eq:scl-heat-per-kg, con nào cần nhiều nhiệt hơn cho mỗi kilôgam, và gấp bao nhiêu lần?
2. Một quả trứng cần 6 phút trong nước sôi. Một quả trứng cùng hình dạng dài hơn 1,2 lần cần bao lâu?
3. Một quả cầu nhỏ bằng đồng nguội đi trong không khí đứng yên. Thời gian để nguội của nó tăng theo $L$ hay theo $L^{2}$? Vì sao?
:::
