---
title: Các quan niệm sai
source: content/E3-optics/12-gratings/07-grt-misconceptions.md
source_hash: "5651d1a9"
translator: agent
reviewed_by: ""
---

Có năm ý sai về cách tử và quang phổ khá phổ biến. Mỗi ý dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:grt-prism (Cách tử hoạt động như lăng kính)
Cả hai đều trải ánh sáng trắng thành các màu, nhưng theo thứ tự ngược nhau và vì những lí do khác nhau. Lăng kính bẻ ánh sáng tím nhiều nhất, vì chiết suất của thủy tinh lớn hơn với sóng ngắn. Cách tử làm ánh sáng đỏ lệch nhiều nhất, vì $\sin\theta_m$ tăng theo $\lambda$ (@eq:grt-equation). Cách tử còn tạo ra nhiều bậc, và cho một phần ánh sáng đi thẳng, không tách màu, ở bậc 0. Các góc của nó chỉ phụ thuộc vào $d$ và $\lambda$, không chứa tính chất nào của vật liệu (@sec:grt-equation).
:::

::: misconception mis:grt-more-lines (Càng nhiều vạch trên milimét thì phân giải càng tốt)
Năng suất phân giải là $mN$, tích của bậc với số vạch được chiếu sáng (@eq:grt-resolving). Bản thân chu kì không có mặt trong đó. Với một cách tử có độ rộng cho trước, càng nhiều vạch trên milimét thì càng ít bậc. Giới hạn trên $2W/\lambda$ đúng với mọi chu kì (@eq:grt-resolving-max). Trong một máy quang phổ thật, khe và đồng tử thường quyết định độ rộng của vạch trước cả cách tử (@sec:grt-spectrometer).
:::

::: misconception mis:grt-cd-dye (Màu của đĩa CD do chất nhuộm tạo ra)
Đĩa CD ép sẵn không chứa chất nhuộm, vậy mà vẫn cho những màu rực rỡ nhất. Các màu dịch chuyển khi đĩa nghiêng, và chúng tuân theo $\lambda = d\sin\theta/m$ với các rãnh ghi cách nhau \qty{1.6}{\micro m} (@sec:grt-cd-dvd). Bút laser cho các chấm sáng ở góc của các bậc, chứ không cho các màu. Chất nhuộm của đĩa ghi được chỉ thêm một sắc màu cố định, không dịch chuyển.
:::

::: misconception mis:grt-dark-line (Vạch tối của Mặt Trời nghĩa là không có ánh sáng ở bước sóng đó)
Lõi của vạch D2 của Mặt Trời vẫn còn 0,045 ánh sáng của dải sáng bên cạnh [@kurucz2005]. Qua một máy quang phổ nhỏ, cũng vạch đó chỉ lõm xuống tới khoảng 0,71. Đó là vì dụng cụ trộn nó với các vùng sáng lân cận (@sec:grt-lines). Vạch tối là chỗ có ít ánh sáng hơn, không phải chỗ không có ánh sáng. Chỉ diện tích của nó, tức độ rộng tương đương, cho biết các nguyên tử đã lấy đi bao nhiêu ánh sáng.
:::

::: misconception mis:grt-no-calibration (Máy quang phổ tự nó đo được bước sóng)
Máy quang phổ đo vị trí của một vạch trên ảnh. Để đổi vị trí thành bước sóng, nó cần $d$, góc của camera và tiêu cự của camera tính bằng điểm ảnh. Không đại lượng nào trong số đó được biết đủ chính xác. Các rãnh ghi của đĩa DVD có thể lệch khỏi khoảng cách danh định tới 4 phần trăm [@ecma267]. Độ lệch đó dời hai vạch D đi nhiều nanômét. Vì thế mọi máy quang phổ đều được hiệu chuẩn trên các vạch đã biết bước sóng. Nó chỉ đáng tin ở gần các vạch đó (@sec:grt-spectrometer).
:::
