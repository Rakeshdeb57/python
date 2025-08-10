#Desktop Notifier Apps

from win10toast import ToastNotifier
Toast = ToastNotifier()

Toast.show_toast("learning time","Hello Rakesh! It is time to learn something new", duration=5)


############################################


from win10toast import ToastNotifier

toast = ToastNotifier()
toast.show_toast("Learn Time",
                 "Hello Eshan, now learning time",
                 duration=10)



