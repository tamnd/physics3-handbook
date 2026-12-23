---
title: Bề mặt, thể tích và nhiệt
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/03-scl-heat.md
source_hash: "b37b3e8f"
translator: agent:f1
reviewed_by: ""
---

Vì sao chuột nhắt ăn nhiều đến thế so với thân hình? Động vật máu nóng tạo nhiệt trong toàn bộ thể tích nhưng mất nhiệt qua da. Định luật bình phương-lập phương cho biết hai đại lượng này đổi theo kích thước ra sao. Cũng định luật ấy cho biết một vật cần bao lâu để nóng lên hay nguội đi.

## Nhiệt tạo ra và nhiệt mất đi

Xét con vật giữ thân nhiệt cao hơn không khí một lượng $\Delta T$. Giả sử mỗi kilôgam cơ thể tạo ra cùng công suất nhiệt $p$. Khi đó con vật tạo ra công suất $pM \propto L^{3}$. Qua lớp da và lớp lông cùng loại, nó mất công suất tỉ lệ với $A\,\Delta T \propto L^{2}\,\Delta T$. Ở trạng thái dừng hai công suất bằng nhau, nên
$$ \Delta T \propto \frac{pM}{A} \propto L . $$ {#eq:scl-heat-balance}
Thế nên với cùng $p$, con vật lớn ấm hơn còn con vật nhỏ lạnh hơn. Muốn giữ cùng $\Delta T$ thì mỗi kilôgam của con vật nhỏ phải tạo nhiều nhiệt hơn:
$$ p \propto \frac{A}{M} \propto \frac{1}{L} \propto M^{-1/3} . $$ {#eq:scl-heat-per-kg}
Điều này đúng cho các động vật cùng hình dạng, cùng loại da và lông, trong cùng không khí. @fig:scl-heat vẽ hai công suất theo kích thước trên các trục logarit.

::: figure fig:scl-heat {fig=f1-07-heat width=1}
Nhiệt tạo ra trong thể tích và nhiệt mất đi qua bề mặt, cho các vật có một hình dạng ở một nhiệt độ, trên các trục logarit. Hai đường thẳng có độ dốc 3 và 2 và cắt nhau tại một kích thước.
:::

::: example ex:scl-mouse (Một con chuột nhắt và một người)
Một con chuột nhắt có khối lượng 20 g và một người có khối lượng 70 kg. Nếu hai bên có cùng hình dạng và cùng lớp lông, con chuột cần nhiều nhiệt hơn cho mỗi kilôgam bao nhiêu lần?

*Kích thước.* $L_\text{person}/L_\text{mouse} = (70/0.020)^{1/3} = 3500^{1/3} = 15.2$.

*Nhiệt.* Theo @eq:scl-heat-per-kg, con chuột cần nhiều nhiệt hơn cho mỗi kilôgam 15,2 lần.

*Ý nghĩa.* So với khối lượng, chuột nhắt ăn nhiều hơn người rất nhiều. Nhưng động vật thật không giữ cùng hình dạng và cùng lớp lông. Chương 8 cho thấy tốc độ tạo nhiệt đo được trên mỗi kilôgam theo một số mũ khác.
:::

## Thời gian để nguội

Một vật cần bao lâu để đạt nhiệt độ của môi trường xung quanh? Câu trả lời tùy vào chỗ nhiệt bị giữ lại, và hai trường hợp cho hai định luật.

*Bề mặt quyết định thời gian.* Giả sử nhiệt truyền dễ dàng bên trong vật. Khi đó mỗi lúc vật chỉ có một nhiệt độ, và bề mặt giữ nhiệt lại. Nhiệt cần lấy đi tỉ lệ với $V$, nhưng công suất thoát ra tỉ lệ với $A$. Vậy thời gian tăng theo $V/A \propto L$. Vật nhỏ bằng kim loại trong không khí lặng thuộc trường hợp này.

*Bên trong quyết định thời gian.* Bây giờ giữ bề mặt ở nhiệt độ môi trường, như khi thả vào nước sôi. Nhiệt phải truyền từ tâm ra bề mặt bằng dẫn nhiệt. Chỉ còn lại kích thước $L$ và hệ số khuếch tán nhiệt $\kappa$ của vật liệu, tính bằng $\mathrm{m^{2}/s}$. Đại lượng này bằng độ dẫn nhiệt chia cho nhiệt dung trên mỗi đơn vị thể tích. Từ chúng chỉ ghép được một thời gian là $L^{2}/\kappa$, nên thời gian để đạt một trạng thái cho trước là
$$ t_\text{cool} = \beta\,\frac{L^{2}}{\kappa} , $$ {#eq:scl-cooling}
với $\beta$ là một số tùy thuộc hình dạng và trạng thái. Vậy vật lớn gấp đôi cần thời gian gấp 4 lần, nếu bề mặt luôn ở nhiệt độ bên ngoài (@fig:scl-cooling). Tập T1 Vật lí nhiệt xét sự truyền nhiệt bằng dẫn nhiệt. Chương 6 của tập B1 cho số Biot, tỉ số quyết định trường hợp nào áp dụng.

::: figure fig:scl-cooling {fig=f1-07-cooling width=1 interactive=scl-cooling}
Nhiệt độ tại tâm của hai quả cầu cùng vật liệu, bán kính $R$ và $2R$, theo thời gian. Lúc đầu bề mặt của chúng được đặt ở nhiệt độ cao hơn. Các chấm đánh dấu 90 % của sự thay đổi.
:::

::: example ex:scl-potato (Một củ khoai tây lớn gấp đôi)
Một củ khoai tây tròn bán kính 2,5 cm được cho vào nước sôi. Lấy $\kappa = \qty{1.4e-7}{m^2/s}$, gần với giá trị của nước. Với một quả cầu có bề mặt được giữ ở nhiệt độ của nước, tâm đạt 90 % của sự thay đổi khi $\kappa t_\text{cool}/R^{2} = 0.304$. Tìm thời gian cho củ khoai tây này và cho một củ khoai tây có bán kính gấp đôi.

*Củ khoai tây nhỏ.* $t_\text{cool} = 0.304 \times (\qty{0.025}{m})^{2}/(\qty{1.4e-7}{m^2/s}) = \qty{1.36e3}{s}$, tức 22,6 phút.

*Củ khoai tây lớn.* Theo @eq:scl-cooling, thời gian dài hơn $2^{2} = 4$ lần: 90,3 phút.

*Ý nghĩa.* Hãy cắt củ khoai tây lớn thành miếng trước khi luộc. Miếng có kích thước bằng một nửa thì chín trong một phần tư thời gian. Trong lò nướng, không khí truyền nhiệt cho bề mặt chậm, nên bề mặt không đạt ngay nhiệt độ của lò. Ở đó thời gian tăng ít hơn 4 lần.
:::

::: check chk:scl-heat
1. Một con chuột chù và một con chuột nhắt có một hình dạng và có khối lượng 5 g và 20 g. Theo @eq:scl-heat-per-kg, con nào cần nhiều nhiệt hơn cho mỗi kilôgam, và gấp bao nhiêu lần?
2. Một quả trứng cần 6 phút trong nước sôi. Một quả trứng cùng hình dạng dài hơn 1,2 lần cần bao lâu?
3. Một quả cầu nhỏ bằng đồng nguội đi trong không khí đứng yên. Thời gian để nguội của nó tăng theo $L$ hay theo $L^{2}$? Vì sao?
:::
